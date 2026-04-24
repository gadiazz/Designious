from utils.common import threading, np

class ThreadCameraWorker:
    def __init__(self, camera_object):
        
        self.camera_object = camera_object
        
        self.frame = None
        self._thread = None
        self._lock = threading.Lock()

    #LOOP WHILE CAMERA IS ACTIVE, GRAB FRAMES AND UPDATE THE FRAME VARIABLE
    #WITH THE LAST FRAME CAPTURED
    def _loop(self):
        while self.camera_object.active:
            self.camera_object.capture.grab()  # limpia buffer

            ret, frame = self.camera_object.capture.read()
            if not ret or frame is None:
                #error to read frame, wait a bit and try again
                return np.array([])
            else:
                with self._lock:
                    self.frame = frame

    def thread_run(self):
        #already running, do nothing and return empty
        if self.camera_object.active:
            return
        else:
            self.camera_object.active = True
            self._thread = threading.Thread(target=self._loop, daemon=True)
            self._thread.start()

    def thread_stop(self):
        #already stopped
        if not self.camera_object.active:
            return
        else:
            self.camera_object.active = False
            
    def get_frame(self):
        with self._lock:
            return self.frame