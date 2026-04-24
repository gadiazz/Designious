from utils.common import BaseModel, Field, IPvAnyAddress, field_validator, ipaddress

class CameraConfigurationValidator(BaseModel):
    camera_name: str = Field(default="main_camera", min_length=1)
    camera_type: int = Field(default=0, ge=0, le=2)  # 0: IP Camera, 1: USB Camera, 2: Other
    ip_address: IPvAnyAddress = Field(default=ipaddress.ip_address("0.0.0.0"))
    port: int = Field(default=1111, ge=1, le=65535)
    username: str = Field(default="admin", min_length=1)
    password: str = Field(default="admin", min_length=1)
    location: str = Field(default="Unknown")
    active: bool = Field(default=False)

    @field_validator("camera_name","username", "password", "location")
    @classmethod
    def validation_func(cls, field_value):
        if not field_value.strip():
            raise ValueError("No puede estar vacío")
        return field_value