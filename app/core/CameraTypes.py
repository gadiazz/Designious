from core.Camera import Camera
from utils.common import cv2

class USBCamera(Camera):
    def __init__(self, execute_capture_initialization: bool = True,device_index = 0, **kwargs,):
        #USB camera type is 1 
        super().__init__(camera_type=1,**kwargs)
        #usb port used (index 0 is the first usb camera detected, index 1 is the second, and so on)
        self.device_index = device_index
        if execute_capture_initialization:
            self.initialize_cv2_capture()
    
    def initialize_cv2_capture(self):
        self.capture = cv2.VideoCapture()
        self.capture.set(cv2.CAP_PROP_BUFFERSIZE, 1)
        self.capture.open(self.device_index)  # Assuming the index USB camera
#==================================================================================================================
class IPCamera(Camera):
    def __init__(self, **kwargs):
        #ip camera type is 0 
        super().__init__(camera_type=0,**kwargs)
        
    def initialize_cv2_capture(self, protocol: str = "https",use_security: bool = False,stream_endpoint: str = "video"):
        self.capture = cv2.VideoCapture()
        self.capture.set(cv2.CAP_PROP_BUFFERSIZE, 1)
        
        if use_security:
            self.capture.open(f"{protocol}://{self._username}:{self._password}@{self._ip_address}:{self._port}/{stream_endpoint}",cv2.CAP_FFMPEG)
        else:
            self.capture.open(f"{protocol}://{self._ip_address}:{self._port}/{stream_endpoint}",cv2.CAP_FFMPEG)
