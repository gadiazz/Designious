from utils.common import cv2
from utils.common import copy
def rescaleFrame(frame,scale: float = 1.0):
        return cv2.resize(copy.deepcopy(frame), (int(frame.shape[1] * scale),int(frame.shape[0] * scale)), interpolation=cv2.INTER_AREA)