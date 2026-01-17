import pygame
pygame.init()
pygame.mixer.music.load('the boss.flac')
pygame.mixer.music.play()
input()
pygame.event.wait()