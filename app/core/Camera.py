from core.CameraConfigurationValidator import CameraConfigurationValidator
from utils.common import ABC, abstractmethod

class Camera(ABC):
    __camera_count = 0
    __used_ip_address = []
    __used_port = []
    #==================================================================================================================
    def __init__(self, **kwargs):
        
        __validated_parameters = CameraConfigurationValidator(**kwargs)

        self.camera_name =f"{__validated_parameters.camera_name}@{Camera.__camera_count}"        
        self._camera_type = self.__validate_camera_type(__validated_parameters)

        self._username = __validated_parameters.username
        self._password = __validated_parameters.password
        self._location = __validated_parameters.location
        self.active = __validated_parameters.active

        #id
        self._camera_id = (f"{self.camera_name}@{self._ip_address}@{self._port}")
        Camera.__camera_count += 1 
        
    #==================================================================================================================
    def __validate_camera_type(self, __validated_parameters):
        if __validated_parameters.camera_type == 0:
            self.__validated_used_parameter(str(__validated_parameters.ip_address),Camera.__used_ip_address)
            self.__validated_used_parameter(str(__validated_parameters.port),Camera.__used_port)            
            self._ip_address = str(__validated_parameters.ip_address)
            self._port = str(__validated_parameters.port) 
            return "IP_Camera"
        elif __validated_parameters.camera_type == 1:
            self._ip_address = None
            self._port = None
            return "USB_Camera"         
        else:
            self._ip_address = None
            self._port = None
            return "Other"

    #==================================================================================================================   
    def __validated_used_parameter(self,__parameter_to_validate, __used_param):
            if __parameter_to_validate in __used_param:
                raise ValueError(f"Value '{__parameter_to_validate}' is already in use in {__used_param}. Please choose a different value.")
            else:
                __used_param.append(str(__parameter_to_validate))
    
    def get_camera_info(self): 
        return {
            "camera_id": self._camera_id,
            "camera_name": self.camera_name,
            "camera_type": self._camera_type,
            "ip_address": self._ip_address,
            "port": self._port,
            "username": self._username,
            "password": self._password,
            "location": self._location,
            "active": self.active,
            "used_ip_addresses": Camera.__used_ip_address,
            "used_ports": Camera.__used_port
        }
    #==================================================================================================================   
    @abstractmethod
    def initialize_cv2_capture(self):
        pass 