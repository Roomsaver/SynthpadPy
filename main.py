import pygame
import tkinter as tk
from tkinter import filedialog

def open_file():
    root = tk.Tk()
    root.withdraw()

    file_path = filedialog.askopenfilename(initialdir='/home/wesley/Downloads/Sample Packs')
    return file_path

def create_sound(file_path):
    return pygame.mixer.Sound(file_path)


def main():
    key_map = [
        {
            "key":"pygame.K_1",
            "sound":""
        },
        {
            "key":"pygame.K_2",
            "sound":""
        },
        {
            "key":"pygame.K_3",
            "sound":""
        },
        {
            "key":"pygame.K_4",
            "sound":""
        },
        {
            "key":"pygame.K_q",
            "sound":""
        },
        {
            "key":"pygame.K_w",
            "sound":""
        },
        {
            "key":"pygame.K_e",
            "sound":""
        },
        {
            "key":"pygame.K_r",
            "sound":""
        },
        {
            "key":"pygame.K_a",
            "sound":""
        },
        {
            "key":"pygame.K_s",
            "sound":""
        },
        {
            "key":"pygame.K_d",
            "sound":""
        },
        {
            "key":"pygame.K_f",
            "sound":""
        },
        {
            "key":"pygame.K_z",
            "sound":""
        },
        {
            "key":"pygame.K_x",
            "sound":""
        },
        {
            "key":"pygame.K_c",
            "sound":""
        },
        {
            "key":"pygame.K_v",
            "sound":""
        }
    ]

    keys_held = []
    keys_held_to_remove = []

    pygame.init()
    pygame.mixer.init()
    pygame.mixer.set_num_channels(64)
    screen = pygame.display.set_mode((1280, 720))
    clock = pygame.time.Clock()
    running = True
    fps = 120
    dt = 0
    modifer_mode = False

    pygame.font.init()
    my_font = pygame.font.SysFont('Comic Sans MS', 30)

    # game_background = 
    
    while running:
        clock.tick(fps)
        keys = pygame.key.get_pressed()
        pygame.key.set_repeat(0)
        # Do all screen stuff here
        screen.fill(255)
        text_surface = my_font.render(str(dt), False, (0, 0, 0))
        screen.blit(text_surface, (10,10))
        # draw squares
        square_index = 0
        for y in range(0, 4):
            for x in range(0, 4):
                if square_index in keys_held:
                    colors = (255, 255, 255)
                else:
                    colors = (100, 100, 100)
                rect = pygame.Rect(320 + (x * 150), 90 + (y * 150), 100, 100)
                pygame.draw.rect(screen, colors, rect)
                square_index += 1
        
        # handle sounds and stuff here

        keys_held = [x for x in keys_held if x not in keys_held_to_remove]
        # keys_held_to_remove.clear()
        # print(keys_held)
        # print(keys_held_to_remove)

        if modifer_mode:
            # keys_held.
            if len(keys_held) > 0:
                key_index = int(keys_held[0])
                file_path = open_file()
                print(type(file_path))
                if type(file_path) != tuple and file_path != '':
                    key_map[key_index]['sound'] = create_sound(file_path)
            modifer_mode = False
        else:
            for x in keys_held:
                if key_map[x]['sound'] is not '':
                    key_map[x]['sound'].play()
                keys_held_to_remove.append(x)

        

        # flip() the display to put your work on screen
        pygame.display.flip()

        # limits FPS to 60
        # dt is delta time in seconds since last frame, used for framerate-independent physics.
        dt = clock.tick(60) / 1000
        if keys[pygame.K_ESCAPE]:
            running = False
            
        keys_held.clear()
        
        for event in pygame.event.get():
            # test events, set key states
            if event.type == pygame.KEYDOWN:
                for x in enumerate(key_map):
                    if event.key==eval(x[1]['key']):
                        # print(x[1]['key'])
                        # if keys[]:
                        keys_held.append(x[0])
            if keys[pygame.K_LSHIFT]:
                modifer_mode = True
            if event.type == pygame.KEYUP:
                keys_held_to_remove.clear()
            if event.type == pygame.QUIT:
                running = False



if __name__ == '__main__':
    main()