import numpy as np

class CameraSensor:
    def __init__(self, camera, timestep):
        self.camera = camera
        self.camera.enable(timestep)
        self.width = camera.getWidth()
        self.height = camera.getHeight()

    def get_image(self):
        """
        Convert Webots camera image to OpenCV format (BGRA -> BGR).
        """
        image_data = self.camera.getImage()
        if not image_data:
            return None
            
        # Convert to numpy array
        img = np.frombuffer(image_data, np.uint8).reshape((self.height, self.width, 4))
        # Convert BGRA to BGR
        return img[:, :, :3]
