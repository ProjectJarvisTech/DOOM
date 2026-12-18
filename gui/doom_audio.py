"""Short cues, mixed separately from the assistant’s voice."""
from pathlib import Path

from PyQt6.QtCore import QObject, QUrl

try:
    from PyQt6.QtMultimedia import QMediaDevices, QSoundEffect
except ImportError:
    QMediaDevices = QSoundEffect = None


class DoomAudio(QObject):
    def __init__(self, parent, volume: int):
        super().__init__(parent)
        self._effects = {}
        self._volume = volume
        self._pending = None

    def set_volume(self, volume: int) -> None:
        self._volume = volume
        if not volume:
            self._pending = None
        for effect in self._effects.values():
            effect.setVolume(volume / 100)
            if not volume:
                effect.stop()

    def play(self, cue: str) -> None:
        if not self._volume or QSoundEffect is None:
            return
        if not self._effects:
            device = QMediaDevices.defaultAudioOutput()
            if device.isNull():
                return
            assets = Path(__file__).resolve().parents[1] / "public" / "assets" / "doom"
            for name in ("power", "interrupt"):
                effect = QSoundEffect(self)
                effect.setAudioDevice(device)
                effect.setVolume(self._volume / 100)
                self._effects[name] = effect
                effect.statusChanged.connect(lambda name=name: self._play_loaded(name))
                effect.setSource(QUrl.fromLocalFile(str(assets / f"{name}.wav")))
        effect = self._effects[cue]
        self._pending = None
        if effect.status() == QSoundEffect.Status.Loading:
            # Initial playback begins only once Qt decodes the short cue.
            self._pending = cue
        elif effect.status() == QSoundEffect.Status.Ready:
            self._play_ready(effect)

    def _play_loaded(self, name):
        effect = self._effects[name]
        if self._pending == name and effect.status() != QSoundEffect.Status.Loading:
            self._pending = None
            if self._volume and effect.status() == QSoundEffect.Status.Ready:
                self._play_ready(effect)

    def _play_ready(self, current):
        for effect in self._effects.values():
            if effect != current and effect.isPlaying():
                effect.stop()
        current.play()
