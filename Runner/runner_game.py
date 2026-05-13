import pygame, sys, random
from pygame.math import Vector2
from random import randint, choice

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__() # this calls the init method of the parent class (pygame.sprite.Sprite) to initialize the sprite
        player_walk_1 = pygame.image.load('graphics/Player/player_walk_1.png').convert_alpha()# imports an image (file path/file name) and converts it for better performance
        player_walk_2 = pygame.image.load('graphics/Player/player_walk_2.png').convert_alpha()# imports an image (file path/file name) and converts it for better performance
        self.player_walk = [player_walk_1, player_walk_2]# this is a list of the player walk frames for animation
        self.player_index = 0
        self.player_jump = pygame.image.load('graphics/Player/jump.png').convert_alpha()# imports an image (file path/file name) and converts it for better performance
        self.image = self.player_walk[int(self.player_index)] # this loads the player image and converts it for better performance
        self.rect = self.image.get_rect(midbottom = (80, 300)) # this
        self.gravity = 0 # this is the gravity for the player (you can change this value to make the player fall faster or slower)  
        self.jump_sound = pygame.mixer.Sound('audio/jump.mp3') # this loads the jump sound (file path) you can change this value to load a different sound
        self.jump_sound.set_volume(0.10) # this sets the volume of the jump sound (you can change this value to make the sound louder or quieter) 
    def player_input(self):
        keys = pygame.key.get_pressed() # this gets the state of all keyboard buttons
        if keys[pygame.K_SPACE] and self.rect.bottom >= 300: # if the space key is pressed and the bottom of the player is greater than or equal to 300 (the ground)
            self.gravity = -20 # this makes the player jump by setting the gravity to a negative value (you can change this value to make the player jump higher or lower)
            self.jump_sound.play() # this plays the jump sound (you can change this value to play a different sound)
    def apply_gravity(self):
        self.gravity += 1 # this adds gravity to the player (you can change this value to make the player fall faster or slower)
        self.rect.y += self.gravity # this moves the player down by the gravity value
        if self.rect.bottom >= 300: # if the bottom of the player is greater than or equal to 300 (the ground)
            self.rect.bottom = 300 # this sets the bottom of the player to 300 (the ground) this and the previos line create a floor so the player doesn't fall out of screens
    def animation_state(self):
        if self.rect.bottom < 300: # if the bottom of the player is less than 300 (the ground) then the player is jumping
            self.image = self.player_jump # this sets the player image to the jump image
        else: # if the bottom of the player is greater than or equal to 300 (the ground) then the player is walking
            self.player_index += 0.1 # this increases the player index by 0.1 (you can change this value to make the animation faster or slower)
            if self.player_index >= len(self.player_walk): # if the player index is greater than or equal to the length of the player walk list
                self.player_index = 0 # this resets the player index to 0 so it loops through the walk animation
            self.image = self.player_walk[int(self.player_index)] # this sets the player image to the current image in the walk animation based on the player index
    def update(self):
        self.player_input() # this calls the player input method to check for player input
        self.apply_gravity() # this calls the apply gravity method to apply gravity to the player
        self.animation_state() # this calls the animation state method to update the player image based on whether the player is jumping or walking

class Obstacle(pygame.sprite.Sprite):
    def __init__(self, type):
        super().__init__() # this calls the init method of the parent class (pygame.sprite.Sprite) to initialize the sprite
        if type == 'fly': # if the type is fly
            fly_frame_1 = pygame.image.load('graphics/fly/fly1.png').convert_alpha()# imports an image (file path/file name) and converts it for better performance
            fly_frame_2 = pygame.image.load('graphics/fly/fly2.png').convert_alpha()# imports an image (file path/file name) and converts it for better performance
            self.frames = [fly_frame_1, fly_frame_2]# this is a list of the fly frames for animation
            y_pos = 210 # this is the y position for the fly (you can change this value to move the fly higher or lower)
        else: # if the type is not fly (it must be snail)
            snail_frame_1 = pygame.image.load('graphics/snail/snail1.png').convert_alpha()# imports an image (file path/file name) and converts it for better performance
            snail_frame_2 = pygame.image.load('graphics/snail/snail2.png').convert_alpha()# imports an image (file path/file name) and converts it for better performance
            self.frames = [snail_frame_1, snail_frame_2]# this is a list of the snail frames for animation
            y_pos = 300 # this is the y position for the snail (you can change this value to move the snail higher or lower)
        
        self.animation_index = 0
        self.image = self.frames[self.animation_index] # this sets the obstacle image to the first frame in the frames list (you can change this value to set it to a different frame)
        self.rect = self.image.get_rect(midbottom = (random.randint(900, 1100), y_pos)) # this sets the rectangle of the obstacle image and sets the midbottom to a random x position between 900 and 1100 and a y position based on whether it's a fly or a snail
    
    def animation_state(self):
        self.animation_index += 0.1 # this increases the animation index by 0.1 (you can change this value to make the animation faster or slower)
        if self.animation_index >= len(self.frames): # if the animation index is greater than or equal to the length of the frames list
            self.animation_index = 0 # this resets the animation index to 0 so it loops through the animation
        self.image = self.frames[int(self.animation_index)] # this sets the obstacle image to the current frame based on the animation index

    def update(self):
        self.animation_state() # this calls the animation state method to update the obstacle image based on the current frame
        self.rect.x -= 6 # this moves the obstacle to the left by 5 pixels (you can change this value to move the obstacle faster or slower)
        self.destroy() # this calls the destroy method to check if the obstacle is off the screen and remove it if it is
    
    def destroy(self):
        if self.rect.x <= -100: # if the x position of the obstacle is less than or equal to -100 (off the screen)
            self.kill() # this removes the obstacle sprite from all groups (you can change this value to remove the obstacle sooner or later)    

def display_score():
    curent_time = int(pygame.time.get_ticks() / 1000) - start_time # this gets the current time in seconds and subtracts the start time to get the score
    score_surface = test_font.render(f'Score: {curent_time}', False, (64,64,64)) # this renders the score text (text, anti-aliasing, color)
    score_rect = score_surface.get_rect(center = (400, 50)) # this gets the rectangle of the score surface and sets the center to (400, 50)
    screen.blit(score_surface, score_rect) # this puts the score surface onto the display surface   
    return curent_time # this returns the current time (score) so it can be used in other parts of the code (like for high score)

def collision_sprite():
    if pygame.sprite.spritecollide(player.sprite, obstacles_group, False): # this checks for a collision between the player sprite and the obstacles group and returns a list of the sprites that collided (you can change this value to do something else when there is a collision)
        obstacles_group.empty() # this removes all the sprites from the obstacles group (you can change this value to remove only the sprites that collided or to do something else when there is a collision)
        return False
    else: 
        return True

# this is the main part of the code that runs the game
pygame.init()# starts pygame
screen = pygame.display.set_mode((800, 400))# creates a display surface/window(width, height)
pygame.display.set_caption("Run N Jump")# sets the title of the window
clock = pygame.time.Clock()# creates a clock object to control the frame rate
test_font = pygame.font.Font('font/Pixeltype.ttf', 50)# creates a font object (file path, size)
game_active = False# this is a variable to check if the game is active or not (you can change this value to start the game)
start_time = 0# this is the start time for the score (you can change this value to start the score)
score = 0
background_music = pygame.mixer.Sound('audio/music.wav') # this loads the background music (file path) you can change this value to load a different music
background_music.set_volume(0.10) # this sets the volume of the background music (
background_music.play(loops = -1) # this plays the background music in a loop (you can change this value to play the music a certain number of times or to not loop it at all)

#####Groups######
player = pygame.sprite.GroupSingle() # this creates a group for the player sprite (you can use this to add more sprites like enemies or power-ups)
player.add(Player()) # this adds a player sprite to the player group
obstacles_group = pygame.sprite.Group() # this creates a group for the obstacles (you can use this to add more obstacles)

sky_surface = pygame.image.load('graphics/Sky.png').convert_alpha()# imports an image (file path/file name) and converts it for better performance
ground_surface = pygame.image.load('graphics/ground.png').convert_alpha()# imports an image (file path/file name) and converts it for better performance

######INTRO SCREEN######
player_stand = pygame.image.load('graphics/Player/player_stand.png').convert_alpha()# imports an image (file path/file name) and converts it for better performance
player_stand = pygame.transform.rotozoom(player_stand, 0, 2)# this scales the player stand surface to twice its size (rectangel, angle, scale)
player_stand_rect = player_stand.get_rect(center = (400, 200))# gets the rectangle of the player stand surface and sets the center to (400, 200)

game_name = test_font.render('Pixel Runner', False, (111, 196, 169))# renders the game name text (text, anti-aliasing, color)
game_name_rect = game_name.get_rect(center = (400, 80))# gets the rectangle of the game name surface and sets the center to (400, 80)

game_message = test_font.render('Press space to run', False, (111, 196, 169))# renders the game message text (text, anti-aliasing, color)
game_message_rect = game_message.get_rect(center = (400, 350))# gets the

######timer##### this sppawns enemeis or obstacle at different times
obstacle_timer = pygame.USEREVENT + 1 # this creates a custom event for the obstacle timer
pygame.time.set_timer(obstacle_timer, 1500) # this sets the timer to trigger

#game will run in this loop
while True:
    
    for event in pygame.event.get():# checks for events
        if event.type == pygame.QUIT:# if the event is quit
            pygame.quit()# quits pygame
            sys.exit()# exits the program

        
        if game_active:# if the game is active
            if event.type == obstacle_timer: # if the event is the obstacle timer and the game is active
                obstacles_group.add(Obstacle(choice(['fly','snail', 'snail', 'snail']))) # this adds a fly obstacle to the obstacles group
        
        else:#if on game over screen space to space to reset
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:# if the key is space
                game_active = True# this sets the game to active (you can change this value to start the game)
                start_time = int(pygame.time.get_ticks() / 1000)# this resets the start time for the score (you can change this value to start the score)
        
        
    if game_active:# if the game is active

        screen.blit(sky_surface, (0, 0)) # this sky surface onto display surface            screen.blit(ground_surface, (0, 300)) # this ground surface onto display surface
        screen.blit(ground_surface, (0, 300)) # this ground surface onto display surface
        score = display_score() # this calls the display score function to show the score on the screen
        
        player.draw(screen) # this draws the player sprite onto the display surface (you can change this value to draw other sprites like enemies or power-ups)
        player.update() # this updates the player sprite (you can change this value to update other sprites like enemies or power-ups)
            
        obstacles_group.draw(screen) # this draws the obstacles onto the display surface (you can change this value to draw other sprites like the player or power-ups)
        obstacles_group.update() # this updates the obstacles (you can change this value to update other sprites like the player or power-ups)
            
        game_active = collision_sprite() # this checks for a collision between the player sprite and the obstacles group and updates the game active variable based on whether there was a collision or not (you can change this value to do something else when there is a collision)
        
        
    else: # if the game is not active go to game over screen
         
        screen.fill((94, 129, 162)) # this fills the display surface with a color (you can change this value to change the background color of the game over screen)
        screen.blit(player_stand, player_stand_rect) # this puts the player stand surface onto display surface            score_message = test_font.render(f'Your score: {score}', False, (111, 196, 169)) # this renders the score message text (text, anti-aliasing, color)
        
        score_message = test_font.render(f'Score: {score}', False, (111, 196, 169)) # this renders the score message text (text, anti-aliasing, color)
        score_message_rect = score_message.get_rect(center = (400, 310)) # this
        screen.blit(game_name, game_name_rect) # this puts the game name surface onto display surface
        screen.blit(game_message, game_message_rect) # this puts the game message surface onto display surface
            
        if score == 0: # if the score is 0 (the player didn't score any points)
            screen.blit(game_message, game_message_rect) # this puts the score message surface onto display surface
        else: # if the score is not 0 (the player scored points)
            screen.blit(score_message, score_message_rect) # this puts the score message surface onto display surface    
        
    # update everything in the game
    pygame.display.update()# updates the display
    clock.tick(60)# limits the frame rate to 60 FPS
