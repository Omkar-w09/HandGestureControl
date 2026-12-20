import keyboard

class GestureController:

    def __init__(self):
        self.accelerating = False
        self.braking = False

    def is_fist(self, lm):
        return (
            lm.landmark[8].y > lm.landmark[5].y and
            lm.landmark[12].y > lm.landmark[9].y and
            lm.landmark[16].y > lm.landmark[13].y and
            lm.landmark[20].y > lm.landmark[17].y
        )

    def is_open_hand(self, lm):
        return (
            lm.landmark[8].y < lm.landmark[5].y and
            lm.landmark[12].y < lm.landmark[9].y and
            lm.landmark[16].y < lm.landmark[13].y and
            lm.landmark[20].y < lm.landmark[17].y
        )

    def process_gesture(self, lm, sw, sh):
        if lm is None:
            # stop keys when no hand
            keyboard.release('up')
            keyboard.release('down')
            self.accelerating = False
            self.braking = False
            return

        # ------------------------------
        # FIST → BRAKE
        # ------------------------------
        if self.is_fist(lm):
            if not self.braking:
                print("BRAKING")
                keyboard.press('down')
                keyboard.release('up')
                self.braking = True
                self.accelerating = False
            return

        # ------------------------------
        # OPEN HAND → ACCELERATE
        # ------------------------------
        if self.is_open_hand(lm):
            if not self.accelerating:
                print("ACCELERATING")
                keyboard.press('up')
                keyboard.release('down')
                self.accelerating = True
                self.braking = False
            return

        # ------------------------------
        # UNKNOWN → STOP BOTH
        # ------------------------------
        keyboard.release('up')
        keyboard.release('down')
        self.accelerating = False
        self.braking = False
        print("IDLE")
