"""Render the Doom portrait's power states without opening a window."""
import unittest

from PyQt6.QtGui import QColor, QImage, QPainter

from gui.theme import C
from gui.ultron_avatar import UltronAvatar


class DoomAvatarTests(unittest.TestCase):
    def test_portrait_fallback_stays_fixed_as_eyes_ease_through_power_states(self):
        avatar = UltronAvatar()
        avatar._model_available = False
        avatar._load_fallback()
        target = avatar._reference_target
        eyes = [(round(target.x() + target.width() * x),
                 round(target.y() + target.height() * .445)) for x in (.387, .626)]
        hood = (round(target.center().x()), round(target.y() + target.height() * .11))

        def frame(seconds, state="LISTENING", muted=False):
            speaking = state == "SPEAKING"
            for _ in range(round(seconds * 100)):
                avatar.step(.01, .65 if speaking else 0, state=state, muted=muted, speaking=speaking)
            image = QImage(240, 300, QImage.Format.Format_RGB32)
            image.fill(QColor(C.BG))
            painter = QPainter(image)
            avatar.paint(painter, 120, 100, 100, C.PRI, C.ACC, C.BG)
            painter.end()
            return image

        avatar.begin_intro()
        closed = frame(.15)
        opening = frame(.40)
        awake = frame(2.0)
        closing = frame(.24, state="SPEAKING", muted=True)
        muted = frame(.5, state="MUTED", muted=True)
        unmuting = frame(.35)
        asleep = frame(.6, state="SLEEPING")
        waking = frame(.35)

        for eye in eyes:
            low = closed.pixelColor(*eye).green()
            high = awake.pixelColor(*eye).green()
            self.assertGreater(high - low, 100)
            for image in (opening, closing, unmuting, waking):
                self.assertLess(low, image.pixelColor(*eye).green())
                self.assertLess(image.pixelColor(*eye).green(), high)
            for image in (muted, asleep):
                self.assertEqual(image.pixelColor(*eye), closed.pixelColor(*eye))

        for image in (opening, awake, closing, muted, unmuting, asleep, waking):
            self.assertEqual(image.pixelColor(*hood), closed.pixelColor(*hood))
