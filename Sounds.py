from pygame import mixer

def load_sounds(Keys):
    sounds = {}
    for key, filename in Keys.items():
        sounds[key] = mixer.Sound(f"Assets/Sounds/{filename}")
    return sounds