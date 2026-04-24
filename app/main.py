from core.ThreadCameraWorker import ThreadCameraWorker
from core.CameraTypes import USBCamera, IPCamera
from core.rescaleFrame import rescaleFrame
from utils.common import cv2
from utils.common import ultralytics
from ultralytics import YOLO

cam = USBCamera( device_index=0,execute_capture_initialization=True,camera_name="camara_del_portatil")
        
cam2 = IPCamera(ip_address="192.168.100.18", port=8554, camera_name="HTTPS_CellphoneCamera",
                username="admin", password="admin", location="Casa")

cam2.initialize_cv2_capture(protocol="https", use_security=True, stream_endpoint="video")

worker_usb = ThreadCameraWorker(cam)
worker_ip = ThreadCameraWorker(cam2)

worker_ip.thread_run()
worker_usb.thread_run()

scale_factor = 0.5  # Ajusta este valor según tus necesidades
# Load the YOLO model
#model = YOLO("services\\ia_models\\yolo26n.pt")

while True:
    

            
    frame_ip = worker_ip.get_frame()
    frame_usb = worker_usb.get_frame()

    if frame_ip is not None:
        #IA_result = model(frame_ip)
        # Obtener el primer resultado y anotarlo
        #annoted_frame = IA_result[0].plot()
        cv2.imshow(cam2.camera_name, rescaleFrame(frame_ip, scale=scale_factor))

    if frame_usb is not None:
        #IA_result2 = model(frame_usb)
        #annoted_frame2 = IA_result2[0].plot()

        cv2.imshow(cam.camera_name, rescaleFrame(frame_usb, scale=scale_factor))

    
    key = cv2.waitKey(1) & 0xFF
    
    print(key)
    
    if key == 27:
        break
    if key == ord('o'):
        scale_factor += 0.01
    if key == ord('p'):
        scale_factor -= 0.01
        
    if scale_factor < 0.2:
        scale_factor = 0.2
    if scale_factor > 1.0:
        scale_factor = 1.0
    #print(cam.get_camera_info(), cam2.get_camera_info())

worker_ip.thread_stop()
worker_usb.thread_stop()
cv2.destroyAllWindows()
print("Cameras stopped, exiting program.")
print(cam.get_camera_info(), cam2.get_camera_info())



