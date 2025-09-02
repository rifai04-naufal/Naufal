from game.sound import load, play, pause
from game.image import open, change, close
from game.level import start, load as load_level, over

# Sound
load.load_sound("bgm.mp3")
play.play_sound("bgm.mp3")
pause.pause_sound()

# Image
open.open_image("hero.png")
change.change_image("hero.png")
close.close_image("hero.png")

# Level
start.start_level(1)
load_level.load_level(1)
over.game_over()
