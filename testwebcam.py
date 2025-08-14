print("Testing pycaw...")
from ctypes import cast, POINTER
print("Imported ctypes")
from comtypes import CLSCTX_ALL
print("Imported comtypes")
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
print("Imported pycaw")
devices = AudioUtilities.GetSpeakers()
interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
volume = cast(interface, POINTER(IAudioEndpointVolume))
volRange = volume.GetVolumeRange()
print("Volume range:", volRange)