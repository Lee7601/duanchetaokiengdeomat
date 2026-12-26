import platform
import subprocess
import json
import plistlib
import re
from collections import Counter
from pathlib import Path

def check_command(cmd):
    try:
        result = subprocess.run([cmd, '--version'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=2)
        if result.returncode == 0: return f"✅ Đã cài ({result.stdout.splitlines()[0].strip()})"
    except: pass
    return "❌ Chưa cài"

# --- Kết nối không dây và USB: dùng để biết máy có thể nối với kính và thiết bị IoT bằng cách nào ---
# Không ghi mật khẩu/tên Wi-Fi, địa chỉ MAC, số sê-ri hay tên thiết bị Bluetooth đã ghép đôi.
class CannotDetect(Exception):
    """Máy này không cho biết thông tin, khác với việc không có thiết bị."""

def run_tool(cmd, timeout=30):
    try:
        result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout)
    except FileNotFoundError:
        raise CannotDetect(f"máy không có lệnh {cmd[0]}")
    except subprocess.TimeoutExpired:
        raise CannotDetect(f"lệnh {cmd[0]} chạy quá {timeout} giây")
    if result.returncode != 0:
        raise CannotDetect(f"lệnh {cmd[0]} báo lỗi")
    return result.stdout

def run_powershell(query):
    script = ("$ErrorActionPreference = 'Stop'; $ProgressPreference = 'SilentlyContinue'; "
              "[Console]::OutputEncoding = [System.Text.Encoding]::UTF8; "
              f"$found = @({query}); ConvertTo-Json -Compress -InputObject $found")
    output = run_tool(["powershell", "-NoProfile", "-NonInteractive", "-Command", script])
    return json.loads(output.decode("utf-8-sig"))

def run_system_profiler(data_type):
    return json.loads(run_tool(["system_profiler", "-json", data_type]))[data_type]

def read_text(path):
    try:
        return path.read_text(encoding="utf-8", errors="replace").strip()
    except OSError:
        return ""

def linux_radio_blocked(kind):
    for radio in Path("/sys/class/rfkill").glob("*"):
        if read_text(radio / "type") == kind and "1" in (read_text(radio / "soft"), read_text(radio / "hard")):
            return True
    return False

# Mỗi hàm find_* trả về danh sách (tên, trạng thái); danh sách rỗng nghĩa là không tìm thấy.
def find_bluetooth(system):
    if system == "Windows":
        # Thiết bị đã ghép đôi có mã bắt đầu bằng BTH, bộ thu phát thật thì không.
        rows = run_powershell(
            "Get-PnpDevice -PresentOnly | Where-Object { $_.Class -eq 'Bluetooth' -and $_.InstanceId -notmatch '^(BTH|SWD)' } "
            "| ForEach-Object { @{ name = [string]$_.FriendlyName; ok = ([string]$_.Status -eq 'OK') } }")
        return [(row["name"], "driver hoạt động" if row["ok"] else "đang bị tắt hoặc driver lỗi") for row in rows]
    if system == "Darwin":
        found = []
        for entry in run_system_profiler("SPBluetoothDataType"):
            # macOS 12 trở lên dùng controller_properties, bản cũ hơn dùng local_device_title.
            details = entry.get("controller_properties") or entry.get("local_device_title")
            if details:
                state = str(details.get("controller_state") or details.get("general_power") or "").lower()
                label = {"attrib_on": "đang bật", "attrib_off": "đang tắt"}.get(state, "không rõ đang bật hay tắt")
                found.append(("Bluetooth của máy Mac", label))
        return found
    state = "đang tắt" if linux_radio_blocked("bluetooth") else "không bị khóa"
    return [(read_text(adapter / "device" / ".." / "product") or "Bộ thu phát Bluetooth", state)
            for adapter in sorted(Path("/sys/class/bluetooth").glob("hci*")) if ":" not in adapter.name]

def find_wifi(system):
    if system == "Windows":
        labels = {"Up": "đã kết nối", "Disconnected": "chưa kết nối", "Disabled": "đang tắt"}
        # 1 = Wireless LAN, 9 = Native 802.11
        rows = run_powershell(
            "Get-NetAdapter -Physical | Where-Object { $_.NdisPhysicalMedium -in 1, 9 } "
            "| ForEach-Object { @{ name = [string]$_.InterfaceDescription; status = [string]$_.Status } }")
        return [(row["name"], labels.get(row["status"], "không rõ trạng thái")) for row in rows]
    if system == "Darwin":
        labels = {"spairport_status_connected": "đã kết nối", "spairport_status_off": "đang tắt",
                  "spairport_status_inactive": "chưa kết nối", "spairport_status_disassociated": "chưa kết nối"}
        return [("Wi-Fi của máy Mac", labels.get(card.get("spairport_status_information"), "không rõ trạng thái"))
                for entry in run_system_profiler("SPAirPortDataType")
                for card in entry.get("spairport_airport_interfaces", [])
                if "spairport_status_information" in card]
    found = []
    for card in sorted(Path("/sys/class/net").glob("*")):
        if (card / "wireless").exists() or (card / "phy80211").exists():
            # Không in tên card vì tên như wlx001122334455 chứa địa chỉ MAC.
            driver = (card / "device" / "driver").resolve().name if (card / "device" / "driver").exists() else "không rõ"
            if linux_radio_blocked("wlan"):
                state = "đang tắt"
            else:
                state = "đã kết nối" if read_text(card / "operstate") == "up" else "chưa kết nối"
            found.append((f"Card Wi-Fi, driver {driver}", state))
    return found

def find_usb(system):
    if system == "Windows":
        # Ưu tiên tên do thiết bị tự báo; tên của điện thoại (nhóm WPD) có thể là tên riêng nên không dùng.
        rows = run_powershell(
            "Get-PnpDevice -PresentOnly | Where-Object { $_.InstanceId -like 'USB\\*' -and $_.InstanceId -notlike '*&MI_*' "
            "-and $_.Service -notlike 'usbhub*' } | ForEach-Object { "
            "$name = ($_ | Get-PnpDeviceProperty -KeyName 'DEVPKEY_Device_BusReportedDeviceDesc' -ErrorAction SilentlyContinue).Data; "
            "if (-not $name -and $_.Class -ne 'WPD') { $name = $_.FriendlyName }; @{ name = [string]$name } }")
        return [(row["name"], "") for row in rows]
    if system == "Darwin":
        # Từ macOS 26, system_profiler SPUSBDataType trả về danh sách rỗng, nên đọc bằng ioreg.
        output = run_tool(["ioreg", "-a", "-l", "-p", "IOUSB"])
        found, waiting = [], [plistlib.loads(output)] if output.strip() else []
        while waiting:
            node = waiting.pop()
            waiting.extend(node.get("IORegistryEntryChildren", []))
            if "idVendor" in node and node.get("bDeviceClass") != 9:  # 9 = hub
                found.append((node.get("USB Product Name") or node.get("kUSBProductString") or "", ""))
        return found
    devices = Path("/sys/bus/usb/devices")
    if not devices.exists():
        raise CannotDetect("Linux ở đây không cho xem cổng USB, thường gặp trong máy ảo, container hoặc WSL")
    found = []
    for device in sorted(devices.glob("*")):
        if (device / "idVendor").exists() and read_text(device / "bDeviceClass") != "09":  # 09 = hub
            model = f"mã {read_text(device / 'idVendor')}:{read_text(device / 'idProduct')}"
            found.append((read_text(device / "product") or f"Thiết bị không tên, {model}", ""))
    return found

def clean_name(name):
    name = re.sub(r"(?i)(?<![0-9a-f])[0-9a-f]{2}([:-]?)(?:[0-9a-f]{2}\1){4}[0-9a-f]{2}(?![0-9a-f])", "[đã ẩn]", name)
    return " ".join(name.split())[:80] or "Thiết bị không tên"

def describe(find):
    system = platform.system()
    try:
        if system not in ("Windows", "Darwin", "Linux"):
            raise CannotDetect(f"chưa hỗ trợ hệ điều hành {system or 'này'}")
        found = find(system)
        if not found and system == "Linux" and "microsoft" in platform.release().lower():
            raise CannotDetect("đang chạy trong WSL, hãy chạy lại bằng Python của Windows")
    except CannotDetect as reason:
        return f"⚠️ Không xác định được ({reason})"
    except Exception as error:
        return f"⚠️ Không xác định được (không đọc được dữ liệu: {type(error).__name__})"
    if not found:
        return "❌ Không tìm thấy" + (" (hoặc Linux chưa nạp driver)" if system == "Linux" else "")
    counts = Counter(clean_name(name) + (f" ({state})" if state else "") for name, state in found)
    return "✅ " + "; ".join(text + (f" ×{count}" if count > 1 else "") for text, count in counts.items())

print("⏳ Đang quét cấu hình máy tính của bạn...")
detailed_os = f"Windows {platform.win32_ver()[0]} (Build {platform.win32_ver()[1]})"
tools = {"Git": "git", "Python": "py", "Pip": "pip"}
tool_status = {name: check_command(cmd) for name, cmd in tools.items()}

markdown_output = f"""
### 📋 THÔNG TIN MÁY TÍNH CỦA BẠN:
- **Hệ điều hành:** {detailed_os}
- **Kiến trúc Chip:** {platform.machine()}
- **Bluetooth:** {describe(find_bluetooth)}
- **Wi-Fi:** {describe(find_wifi)}
- **Thiết bị USB đang cắm:** {describe(find_usb)}
- **Trạng thái Git:** {tool_status['Git']}
- **Trạng thái Python:** {tool_status['Python']}
"""
print(markdown_output)
with open("ai_context_ready.txt", "w", encoding="utf-8") as f:
    f.write(markdown_output)
print("🎉 Xong! Đã lưu kết quả ra file ai_context_ready.txt ngoài Desktop.")