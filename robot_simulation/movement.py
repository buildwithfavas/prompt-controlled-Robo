class MovementController:
    def __init__(self, left_motor, right_motor, max_speed=6.28):
        self.left_motor = left_motor
        self.right_motor = right_motor
        self.max_speed = max_speed
        
        # Initialize motors
        self.left_motor.setPosition(float('inf'))
        self.right_motor.setPosition(float('inf'))
        self.left_motor.setVelocity(0.0)
        self.right_motor.setVelocity(0.0)

    def stop(self):
        self.left_motor.setVelocity(0.0)
        self.right_motor.setVelocity(0.0)

    def move_forward(self, speed_ratio=1.0):
        speed = self.max_speed * speed_ratio
        self.left_motor.setVelocity(speed)
        self.right_motor.setVelocity(speed)

    def turn_left(self, speed_ratio=0.5):
        speed = self.max_speed * speed_ratio
        self.left_motor.setVelocity(-speed)
        self.right_motor.setVelocity(speed)

    def turn_right(self, speed_ratio=0.5):
        speed = self.max_speed * speed_ratio
        self.left_motor.setVelocity(speed)
        self.right_motor.setVelocity(-speed)

    def navigate_to_target(self, cx, frame_width, area):
        """
        Simple proportional navigation logic.
        cx: x-center of detected object
        frame_width: width of camera frame
        area: area of detected object
        """
        center_threshold = 20 # pixels
        area_stop_threshold = 50000 # area in pixels when to stop (close enough)
        
        frame_center = frame_width / 2
        
        if area > area_stop_threshold:
            self.stop()
            return True # Target reached
            
        error = cx - frame_center
        
        if abs(error) < center_threshold:
            # Object is centered, move forward
            self.move_forward(0.8)
        elif error < 0:
            # Object is to the left, turn left
            self.turn_left(0.3)
        else:
            # Object is to the right, turn right
            self.turn_right(0.3)
            
        return False
