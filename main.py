import pygame
from math import sin,cos,radians
from random import choice,randint
from sys import exit



pygame.init()
pygame.font.init()
pygame.mixer.init()

BLACK = (0,0,0)
WHITE = (255,255,255)
RED = (255,0,0)
GREEN = (0,255,0)
BLUE = (0,0,255)
PURPLE = (255,0,255)
GRAY = (64,64,64)
YELLOW = (255,255,0)
ORANGE = (255,128,0)

color_list = [RED,GREEN,BLUE]
bullet_list = []
enemy_list = []
explosion_list = []
enemy_bullet_list = []

girl_miscellaneous_snd_list = [pygame.mixer.Sound(f"./Karen Cenon/miscellaneous_{num}_karen.wav") for num in range(1,10)]
girl_death_snd_list = [pygame.mixer.Sound(f"./Karen Cenon/death_{num}_karen.wav") for num in range(1,10)]
girl_hurt_snd_list = [pygame.mixer.Sound(f"./Karen Cenon/damage_{num}_karen.wav") for num in range(1,10)]
confirmation_snd_list = [pygame.mixer.Sound(f"./Karen Cenon/confirmation_{num}_karen.wav") for num in range(1,10)]
hit_snd_list = [pygame.mixer.Sound(f"{hit_sound}.ogg") for hit_sound in ("Hit","Hit2","Hit3")]
hurt_snd_list = [pygame.mixer.Sound(f"{hurt_sound}.ogg") for hurt_sound in ("hurt_snd_1","hurt_snd_2","hurt_snd_3")]
player_shoot_snd = pygame.mixer.Sound("shoot.ogg")
player_bullet_ricochet = pygame.mixer.Sound("Bulletsound.ogg")
player_bullet_ricochet.set_volume(0.33)
player_shoot_snd.set_volume(0.75)
player_explo_snd = pygame.mixer.Sound("boom.wav")
pygame.mixer.music.load("dust1.mp3")
pygame.mixer.music.set_volume(0.5)


class Explosion:
    def __init__(self,pos,image_list,size):
        self.pos = pygame.Vector2(*pos)
        self.size = size
        self.image_list = [pygame.transform.scale(frame,size) for frame in image_list]
        
        self.frame_index = 0
        self.image = self.image_list[int(self.frame_index)]
        self.rect = self.image.get_rect(center = (self.pos))
        
        self.display_surface = pygame.display.get_surface()
        self.frame_speed = 12

        self.active = True

    def update(self,delta_time):
        self.frame_index += self.frame_speed * delta_time

        self.image = self.image_list[int(self.frame_index)%len(self.image_list)]

        if self.frame_index > len(self.image_list):
            self.active = False


    def draw(self):
        self.display_surface.blit(self.image,self.rect)

class Enemy:
    def __init__(self,pos,dir_vec,color,speed,type,radius,sprite_dict):
        self.pos = pygame.Vector2(*pos)
        self.dir_vec = dir_vec
        self.color = color
        self.speed = speed
        self.type = type
        self.timer = pygame.time.get_ticks()
        self.timer_max_duration = 2000
        self.radius = radius
        self.display_surface = pygame.display.get_surface()
        self.collision_rect = pygame.Rect(self.pos.x - self.radius,self.pos.y - self.radius,self.radius*2,self.radius*2)
        self.active = True
        self.anim_list = sprite_dict
        self.frame_index = 0.0
        self.frame_speed = 2
        self.image = self.anim_list[int(self.frame_index)]
        self.rect = self.image.get_rect(center = self.pos)
        self.player_direction = pygame.Vector2(0,0)

        if self.type == 5:
            self.angle_deg = 0
            self.rotation_speed = 60
            self.x_center_dist = 300
            self.y_center_dist = 300
            self.origin_pos = pygame.Vector2(self.display_surface.get_width()/2,self.display_surface.get_height()/2)
        elif self.type == 6:
            self.angle_deg = 180
            self.rotation_speed = -60
            self.x_center_dist = 350
            self.y_center_dist = 350
            self.origin_pos = pygame.Vector2(self.display_surface.get_width()/2,self.display_surface.get_height()/2)


    def get_player_direction(self,player_obj):
        x_dist = player_obj.pos.x - self.pos.x
        y_dist = player_obj.pos.y - self.pos.y
        self.player_direction = pygame.Vector2(x_dist,y_dist).normalize()

    def update(self,delta_time,hud_space):

        if randint(1,1000) == 1:
            enemy_bullet_list.append(Bullet(self.pos,self.player_direction,10,RED,200))

        self.frame_index += self.frame_speed * delta_time
        if self.frame_index >= len(self.anim_list):
            self.frame_index = 0
        

        # self.image = self.anim_list[int(self.frame_index) % len(self.anim_list)]
        self.image = self.anim_list[int(self.frame_index)]
        self.rect = self.image.get_rect(center = self.pos)

        if self.type == 1:
            if pygame.time.get_ticks() > self.timer + self.timer_max_duration:
                self.timer = pygame.time.get_ticks()
            elif pygame.time.get_ticks() > self.timer + 1500:
                self.dir_vec.x = -1
            elif pygame.time.get_ticks() > self.timer + 1000:
                self.dir_vec.x = 1
            elif pygame.time.get_ticks() > self.timer + 500:
                self.dir_vec.x = 0
        elif self.type == 2:
            if pygame.time.get_ticks() > self.timer + self.timer_max_duration:
                self.timer = pygame.time.get_ticks()
            elif pygame.time.get_ticks() > self.timer + 1500:
                self.dir_vec.x = 1
            elif pygame.time.get_ticks() > self.timer + 1000:
                self.dir_vec.x = -1
            elif pygame.time.get_ticks() > self.timer + 500:
                self.dir_vec.x = 0

        elif self.type == 3:
            if pygame.time.get_ticks() > self.timer + self.timer_max_duration:
                self.timer = pygame.time.get_ticks()
            elif pygame.time.get_ticks() > self.timer + 1500:
                self.dir_vec.y = 1
            elif pygame.time.get_ticks() > self.timer + 1000:
                self.dir_vec.y = -1
            elif pygame.time.get_ticks() > self.timer + 500:
                self.dir_vec.y = 0

        elif self.type == 4:
            if pygame.time.get_ticks() > self.timer + self.timer_max_duration:
                self.timer = pygame.time.get_ticks()
            elif pygame.time.get_ticks() > self.timer + 1500:
                self.dir_vec.y = -1
            elif pygame.time.get_ticks() > self.timer + 1000:
                self.dir_vec.y = 1
            elif pygame.time.get_ticks() > self.timer + 500:
                self.dir_vec.y = 0


        if self.type == 5:
            self.angle_deg += self.rotation_speed * delta_time
            self.angle_deg = self.angle_deg % 360
            self.dir_vec.x = cos(radians(self.angle_deg))
            self.dir_vec.y = sin(radians(self.angle_deg))
            self.pos.x = self.origin_pos.x + self.x_center_dist * self.dir_vec.x
            self.pos.y = self.origin_pos.y + self.y_center_dist * self.dir_vec.y
        elif self.type == 6:
            self.angle_deg += self.rotation_speed * delta_time
            self.angle_deg = self.angle_deg % 360
            self.dir_vec.x = cos(radians(self.angle_deg))
            self.dir_vec.y = sin(radians(self.angle_deg))
            self.pos.x = self.origin_pos.x + self.x_center_dist * self.dir_vec.x
            self.pos.y = self.origin_pos.y + self.y_center_dist * self.dir_vec.y

        else:
            self.pos.x += self.speed * self.dir_vec.x * delta_time
            self.pos.y += self.speed * self.dir_vec.y * delta_time

        self.collision_rect.centerx = self.pos.x
        self.collision_rect.centery = self.pos.y


        if self.pos.x < 0:
            self.pos.x = self.display_surface.get_width() - self.radius - hud_space
            
        elif self.pos.x > self.display_surface.get_width() - hud_space:
            
            self.pos.x = self.radius
            

        if self.pos.y < 0:
            self.pos.y = self.display_surface.get_height() - self.radius
        elif self.pos.y > self.display_surface.get_height():
            self.pos.y = self.radius

        self.rect.centerx = self.pos.x
        self.rect.centery = self.pos.y


    def draw(self):
        # pygame.draw.circle(self.display_surface,self.color,self.pos,self.radius)
        self.display_surface.blit(self.image,self.rect)
        # pygame.draw.rect(self.display_surface,WHITE,self.collision_rect,2)


class Bullet:
    def __init__(self,pos,dir_vec,radius,color,speed):
        self.pos = pygame.Vector2(*pos)
        self.dir_vec = dir_vec
        self.radius = radius
        self.collision_rect = pygame.Rect(self.pos.x - radius,self.pos.y - radius,20,20)
        self.active = True
        self.display_surface = pygame.display.get_surface()
        self.color = color
        self.speed = speed
        self.life_time = 3000
        self.life_timer = pygame.time.get_ticks()

    def update(self,delta_time,hud_space):
        if pygame.time.get_ticks() > self.life_timer + self.life_time:
            self.active = False

        self.pos.x += self.dir_vec.x * self.speed * delta_time
        self.pos.y += self.dir_vec.y * self.speed * delta_time

        if self.pos.x < -100 or self.pos.x > self.display_surface.get_width() + 100:
            self.active = False

        if self.pos.y < -100 or self.pos.y > self.display_surface.get_height() + 100:
            self.active = False

        self.collision_rect.center = self.pos

        if self.collision_rect.left < 0:
            player_bullet_ricochet.play()
            self.collision_rect.left = 0
            self.pos.x = self.collision_rect.centerx
            self.pos.y = self.collision_rect.centery
            self.dir_vec.x *= -1
        elif self.collision_rect.right > self.display_surface.get_width() - hud_space:
            player_bullet_ricochet.play()
            self.collision_rect.right = self.display_surface.get_width() - hud_space
            self.pos.x = self.collision_rect.centerx
            self.pos.y = self.collision_rect.centery
            self.dir_vec.x *= -1

        if self.collision_rect.top < 0:
            player_bullet_ricochet.play()
            self.collision_rect.top = 0
            self.pos.x = self.collision_rect.centerx
            self.pos.y = self.collision_rect.centery
            self.dir_vec.y *= -1
        elif self.collision_rect.bottom > self.display_surface.get_height():
            player_bullet_ricochet.play()
            self.collision_rect.bottom = self.display_surface.get_height()
            self.pos.x = self.collision_rect.centerx
            self.pos.y = self.collision_rect.centery
            self.dir_vec.y *= -1


    def draw(self):
        pygame.draw.circle(self.display_surface,self.color,self.pos,self.radius)
        # pygame.draw.rect(self.display_surface,WHITE,self.collision_rect,2)

class Player:
    def __init__(self,pos,color):
        self.pos = pygame.Vector2(*pos)
        self.color = color
        self.angle_deg = 0
        self.rotation_speed = 180
        turret_surf = pygame.Surface((100,100)).convert_alpha()
        # turret_surf.fill(BLACK)
        turret_surf.set_colorkey(BLACK)
        pygame.draw.rect(turret_surf,self.color,(20,20,60,60))
        pygame.draw.rect(turret_surf,self.color,(80,40,20,20))
        self.rect = turret_surf.get_rect(center = (self.pos))
        self.original_img = turret_surf.copy()
        self.display_surface = pygame.display.get_surface()
        self.rotated_img = self.original_img.copy()
        self.collision_rect = self.rect.copy()
        self.collision_rect = self.collision_rect.inflate(-40,-40)
        self.driving_speed = 400
        self.forward_vector = pygame.Vector2(0,0)
        self.side_ways_vector = pygame.Vector2(0,0)

        self.last_shot_timer = 0
        self.shot_interval = 250

        self.health = 100
        self.max_health = self.health
        self.hit_timer = 0
        self.hit_cooldown_time = 2000
        self.is_hit = False
        self.draw_flag = True
        self.is_alive = True

    def hit_cooldown_timer(self):
        if self.is_hit:
            if pygame.time.get_ticks() > self.hit_timer + self.hit_cooldown_time:
                self.is_hit = False
                self.hit_timer = pygame.time.get_ticks()
                

            # print(sin(radians(pygame.time.get_ticks())))
            if sin(radians(pygame.time.get_ticks())) > 0:
                self.draw_flag = False
            else:
                self.draw_flag = True
        else:
            self.draw_flag = True

    def take_damage(self,damage_amount):
        if self.health > 0:
            self.health -= damage_amount
            if self.health <= 0:
                self.health = 0

    def update(self,delta_time,bullet_list_len,hud_space):
        self.forward_vector = pygame.Vector2(cos(radians(self.angle_deg)),-sin(radians(self.angle_deg)))
        self.side_ways_vector = pygame.Vector2(cos(radians(self.angle_deg + 90)),-sin(radians(self.angle_deg + 90)))
        keys_pressed = pygame.key.get_pressed()
        if keys_pressed[pygame.K_a]:
            self.angle_deg += self.rotation_speed * delta_time
        elif keys_pressed[pygame.K_d]:
            self.angle_deg -= self.rotation_speed * delta_time

        if keys_pressed[pygame.K_w]:
            self.pos.x += self.driving_speed * self.forward_vector.x * delta_time
            self.pos.y += self.driving_speed * self.forward_vector.y * delta_time
        elif keys_pressed[pygame.K_s]:
            self.pos.x += self.driving_speed * -self.forward_vector.x * delta_time
            self.pos.y += self.driving_speed * -self.forward_vector.y * delta_time

        if keys_pressed[pygame.K_LEFT]:
            self.pos.x += self.driving_speed * self.side_ways_vector.x * delta_time
            self.pos.y += self.driving_speed * self.side_ways_vector.y * delta_time
        elif keys_pressed[pygame.K_RIGHT]:
            self.pos.x += self.driving_speed * -self.side_ways_vector.x * delta_time
            self.pos.y += self.driving_speed * -self.side_ways_vector.y * delta_time


        if keys_pressed[pygame.K_SPACE] and bullet_list_len < 3:
                if (pygame.time.get_ticks() > self.last_shot_timer + self.shot_interval):
                    player_shoot_snd.play()
                    bullet_list.append(Bullet((self.pos.x + 60 * self.forward_vector.x,self.pos.y + 60 * self.forward_vector.y),self.forward_vector,10,choice(color_list),800))
                    self.last_shot_timer = pygame.time.get_ticks()

        self.angle_deg = self.angle_deg % 360

        self.rotated_img = pygame.transform.rotozoom(self.original_img,self.angle_deg,1)
        # self.rotated_img.set_colorkey(BLACK)
        self.rect = self.rotated_img.get_rect(center = self.rect.center)

        self.collision_rect.center = self.rect.center

        self.rect.centerx = self.pos.x
        self.rect.centery = self.pos.y

        if self.collision_rect.left < 0:
            self.collision_rect.left = 0
            self.rect.centerx = self.collision_rect.centerx
            self.pos.x = self.rect.centerx
        elif self.collision_rect.right > self.display_surface.get_width() - hud_space:
            self.collision_rect.right = self.display_surface.get_width() - hud_space
            self.rect.centerx = self.collision_rect.centerx
            self.pos.x = self.rect.centerx

        if self.collision_rect.top < 0:
            self.collision_rect.top = 0
            self.rect.centery = self.collision_rect.centery
            self.pos.y = self.rect.centery
        elif self.collision_rect.bottom > self.display_surface.get_height():
            self.collision_rect.bottom = self.display_surface.get_height()
            self.rect.centery = self.collision_rect.centery
            self.pos.y = self.rect.centery


        self.hit_cooldown_timer()

    def draw(self):
        if self.draw_flag:
            self.display_surface.blit(self.rotated_img,self.rect)
            # pygame.draw.rect(self.display_surface,WHITE,self.collision_rect,2)



def player_bullet_vs_enemy(enemies_blasted,explosion_img_list,enemy_is_hit):
    for b in bullet_list:
        for e in enemy_list:
            if b.collision_rect.colliderect(e.collision_rect):
                explosion_list.append(Explosion(e.pos,explosion_img_list,(50,50)))
                choice(hurt_snd_list).play()
                b.active = False
                e.active = False
                enemies_blasted += 1
                enemy_is_hit = True
    return enemies_blasted,enemy_is_hit

def check_gameover_state(player_object,game_state,gamestate_dict,explosion_img_list):
    if player_object.health <= 0:
        game_state = gamestate_dict["game_over"]
        player_object.draw_flag = False
        explosion_list.append(Explosion(player_object.pos,explosion_img_list,(100,100)))
        player_explo_snd.play()
    return game_state

def check_win_state(enemy_list,game_state,gamestate_dict):
    if len(enemy_list) <= 0:
        game_state = gamestate_dict["game_won"]
    return game_state

def player_vs_enemy_collision(player_object):
    if not player_object.is_hit:
        for e in enemy_list:
            if e.collision_rect.colliderect(player_object.collision_rect):
                choice(hit_snd_list).play()
                choice(girl_hurt_snd_list).play()
                player_object.hit_timer = pygame.time.get_ticks()
                player_object.is_hit = True
                player_object.take_damage(25)

def player_vs_enemy_bullet_collision(player_object):
    if not player_object.is_hit:
        for e_b in enemy_bullet_list:
            if e_b.collision_rect.colliderect(player_object.collision_rect):
                choice(hit_snd_list).play()
                choice(girl_hurt_snd_list).play()
                player_object.hit_timer = pygame.time.get_ticks()
                player_object.is_hit = True
                player_object.take_damage(10)

def draw_text(draw_surf,font,text_string,pos,color):
    text_surf = font.render(text_string,True,color)
    text_surf_rect = text_surf.get_rect(topleft = pos)
    draw_surf.blit(text_surf,text_surf_rect)


def draw_player_healthbar(draw_surf,player_health,player_max_health,pos,width,height):
    health_ratio = player_health / player_max_health
    current_color = GREEN
    health_bar_rect = pygame.Rect(pos[0],pos[1],width * health_ratio,height)
    healthbar_bg_rect = pygame.Rect(pos[0],pos[1],width,height)
    healthbar_bg_col = PURPLE
    if 1.0 > health_ratio > 0.66:
        current_color = GREEN
    elif 0.66 > health_ratio > 0.33:
        current_color = YELLOW
    elif 0.33 > health_ratio > 0.0:
            current_color = RED
    pygame.draw.rect(draw_surf,healthbar_bg_col,healthbar_bg_rect)
    pygame.draw.rect(draw_surf,current_color,health_bar_rect)


def extract_spritesheet_frames(sprite_sheet,num_of_frames,color_key):
    sprite_frame_list = []
    frame_width = sprite_sheet.get_width() / num_of_frames
    frame_height = sprite_sheet.get_height()
    frame_rect = pygame.Rect(0,0,frame_width,frame_height)
    for current_f_num in range(num_of_frames):
        frame_rect.x = current_f_num * frame_width
        extracted_frame_surf = sprite_sheet.subsurface(frame_rect)
        extracted_frame_surf.set_colorkey(color_key)
        sprite_frame_list.append(extracted_frame_surf)
    return sprite_frame_list

def title(title_image,clock,screen,fps_cap,current_game_state,game_state_dict,title_font,confirmation_snd_list):
    title_image = pygame.transform.scale(title_image,(screen.get_width(),screen.get_height()))
    run = True
    while run:
        clock.tick(fps_cap)
        screen.fill(BLACK)
        screen.blit(title_image,(0,0))

        draw_text(screen,title_font,"My Pink Li'l Hover Tank",(100,20),PURPLE)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()
                exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    run = False
                    pygame.quit()
                    exit()

                if event.key == pygame.K_RETURN:
                    choice(confirmation_snd_list).play()
                    current_game_state = game_state_dict["game_run"]
                    return current_game_state

        pygame.display.update()

def game_over_screen(game_over_image,clock,screen,fps_cap):
    run = True
    while run:
        clock.tick(fps_cap)
        screen.fill(PURPLE)
        screen.blit(game_over_image,(0,0))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    run = False


        pygame.display.update()


def game_won_screen(game_won_image,clock,screen,fps_cap):
    run = True
    while run:
        clock.tick(fps_cap)
        screen.fill(YELLOW)
        screen.blit(game_won_image,(0,0))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    run = False

        pygame.display.update()

def main():
    screen_width = 1024
    screen_height = 768
    hud_space = 200
    app_title = "My Pink Little Hover Tank"
    fps_cap = 60
    screen = pygame.display.set_mode((screen_width + hud_space,screen_height))
    pygame.display.set_caption(app_title)
    clock = pygame.time.Clock()
    # custom_icon = pygame.image.load("pretty_girl.png").convert_alpha()
    # pygame.display.set_icon(custom_icon)

    title_screen_img = pygame.image.load("title_screen_game_resized.png").convert()
    win_screen_img = pygame.transform.scale(pygame.image.load("win_screen.jpg").convert(),(screen_width + hud_space,screen_height))
    game_over_screen_img = pygame.transform.scale(pygame.image.load("game_over_screen.jpg").convert(),(screen_width + hud_space,screen_height))

    explosion_frame_list = extract_spritesheet_frames(pygame.image.load("kaboom.png"),6,BLACK)
    emmy_face_frame_list = extract_spritesheet_frames(pygame.transform.scale2x(pygame.image.load("emmy_doom_mugshot.png")),8,PURPLE)
    custom_icon = emmy_face_frame_list[0]
    pygame.display.set_icon(custom_icon)
    
    title_font = pygame.font.Font("Laffayette_Comic_Pro.ttf",80)

    bg_image = pygame.transform.scale(pygame.image.load("bg_stars_2.png").convert(),(screen_width,screen_height))

    hud_bg_rect = pygame.Rect(screen_width,0,hud_space,screen_height)

    enemy_sprite_dict = {
    "green" : [pygame.image.load(f"{file_name}.png").convert_alpha() for file_name in ("green_3","green_3_2")],
    "red" : [pygame.image.load(f"{file_name}.png").convert_alpha() for file_name in ("red_5","red_5_2")],
    "yellow":[pygame.image.load(f"{file_name}.png").convert_alpha() for file_name in ("yellow_5","yellow_5_2")]
    }

    player_turret = Player((screen_width/2,screen_height/2),PURPLE)

    enemy_target_1 = Enemy((screen_width/2,100),pygame.Vector2(1,0),YELLOW,400,1,20,enemy_sprite_dict[choice(("green","red","yellow"))])
    enemy_target_2 = Enemy((screen_width/2,50),pygame.Vector2(-1,0),ORANGE,400,2,20,enemy_sprite_dict[choice(("green","red","yellow"))])

    enemy_target_3 = Enemy((100,screen_height/2),pygame.Vector2(0,1),"chocolate1",400,3,20,enemy_sprite_dict[choice(("green","red","yellow"))])
    enemy_target_4 = Enemy((50,screen_height/2),pygame.Vector2(0,-1),"maroon",400,4,20,enemy_sprite_dict[choice(("green","red","yellow"))])

    enemy_target_5 = Enemy((screen_width/2,screen_height-100),pygame.Vector2(1,0),YELLOW,400,1,20,enemy_sprite_dict[choice(("green","red","yellow"))])
    enemy_target_6 = Enemy((screen_width/2,screen_height-50),pygame.Vector2(-1,0),ORANGE,400,2,20,enemy_sprite_dict[choice(("green","red","yellow"))])

    enemy_target_7 = Enemy((screen_width - 100,screen_height/2),pygame.Vector2(0,1),"chocolate1",400,3,20,enemy_sprite_dict[choice(("green","red","yellow"))])
    enemy_target_8 = Enemy((screen_width - 50,screen_height/2),pygame.Vector2(0,-1),"maroon",400,4,20,enemy_sprite_dict[choice(("green","red","yellow"))])

    enemy_target_9 = Enemy((screen_width/2 + 100,screen_height/2),pygame.Vector2(0,0),"darkorchid",400,5,20,enemy_sprite_dict[choice(("green","red","yellow"))])
    enemy_target_10 = Enemy((screen_width/2 - 100,screen_height/2),pygame.Vector2(0,0),"darkslateblue",400,6,20,enemy_sprite_dict[choice(("green","red","yellow"))])

    enemy_list.append(enemy_target_1)
    enemy_list.append(enemy_target_2)
    enemy_list.append(enemy_target_3)
    enemy_list.append(enemy_target_4)
    enemy_list.append(enemy_target_5)
    enemy_list.append(enemy_target_6)
    enemy_list.append(enemy_target_7)
    enemy_list.append(enemy_target_8)
    enemy_list.append(enemy_target_9)
    enemy_list.append(enemy_target_10)

    hud_font = pygame.font.Font("Laffayette_Comic_Pro.ttf",15)
    hud_font_small = pygame.font.Font("Laffayette_Comic_Pro.ttf",10)
    enemies_blasted = 0

    game_state = {
        "game_title" : -1,
        "game_over" : 0,
        "game_run" : 1,
        "game_won" : 2,
    }
    current_state = game_state["game_title"]

    # explosion_object = Explosion((100,100),explosion_frame_list,(100,100))
    # explosion_list.append(explosion_object)
    

    if current_state == game_state["game_title"]:
        # pygame.time.delay(15000)
        # choice(confirmation_snd_list).play()
        current_state = title(title_screen_img,clock,screen,fps_cap,current_state,game_state,title_font,confirmation_snd_list)



    if current_state == game_state["game_run"]:
        pygame.mixer.music.play(loops=-1)
        game_over_timer = 0
        game_over_wait_duration = 2000

        emmy_face_index = 0
        current_emmy_mug_shot = emmy_face_frame_list[emmy_face_index]
        hit_frame_chosen = False
        face_frame_timer = 0
        face_frame_delay = 500
        enemy_is_hit = False
        enemy_hit_frame_chosen = False


    # main section
        run = True
        while run:
            delta_time = clock.tick(fps_cap) / 1000
            screen.fill(GRAY)
            screen.blit(bg_image,(0,0))
            pygame.draw.rect(screen,BLACK,hud_bg_rect)

            draw_text(screen,hud_font,f"Invaders Blasted: {enemies_blasted}",(screen_width +10,50),PURPLE)
            draw_text(screen,hud_font,f"Armor Points: {player_turret.health}",(screen_width + 10,80),PURPLE)
            draw_player_healthbar(screen,player_turret.health,player_turret.max_health,(screen_width + 10,100),180,20)

            draw_text(screen,hud_font,"Controls:",(screen_width + 10,400),PURPLE)
            draw_text(screen,hud_font,"W : Forward",(screen_width + 10,430),PURPLE)
            draw_text(screen,hud_font,"S : Backward",(screen_width + 10,460),PURPLE)
            draw_text(screen,hud_font,"A : Turn Left",(screen_width + 10,490),PURPLE)
            draw_text(screen,hud_font,"D : Turn Right",(screen_width + 10,520),PURPLE)
            draw_text(screen,hud_font,"LEFT: Strafe Left",(screen_width + 10,550),PURPLE)
            draw_text(screen,hud_font,"RIGHT: Strafe Right",(screen_width + 10,580),PURPLE)
            draw_text(screen,hud_font,"SPACE: Fire Blaster",(screen_width + 10,610),PURPLE)

            draw_text(screen,hud_font_small,"(c)2025 Merlin's Maker Spaces/",(screen_width + 10,screen_height - 100),PURPLE)
            draw_text(screen,hud_font_small,"Cauldron Cats Comics",(screen_width + 10,screen_height - 80),PURPLE)

            if player_turret.is_hit:
                if not hit_frame_chosen:
                    emmy_face_index = choice((3,5))
                    hit_frame_chosen = True

            elif enemy_is_hit and randint(1,10) == 5:
                if not enemy_hit_frame_chosen:
                    emmy_face_index = choice((4,6,7))
                    enemy_is_hit = False
            else:
                hit_frame_chosen = False
                enemy_hit_frame_chosen = False

                if pygame.time.get_ticks() >= face_frame_timer + face_frame_delay:
                    emmy_face_index = choice((0,1,2))
                    face_frame_timer = pygame.time.get_ticks()
                    face_frame_delay = randint(500,1000)



            # screen.blit(explosion_frame_list[4],(100,100))
            current_emmy_mug_shot = emmy_face_frame_list[emmy_face_index]
            screen.blit(current_emmy_mug_shot,(screen_width + 10,200))

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    run = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        run = False
            #update section
            if not((current_state == game_state["game_over"]) or (current_state == game_state["game_won"])):
                player_turret.update(delta_time,len(bullet_list),hud_space)
                enemies_blasted,enemy_is_hit = player_bullet_vs_enemy(enemies_blasted,explosion_frame_list,enemy_is_hit)
                player_vs_enemy_collision(player_turret)
                player_vs_enemy_bullet_collision(player_turret)
                for e in enemy_list:
                    e.update(delta_time,hud_space)
                    e.get_player_direction(player_turret)
                    if not e.active:
                        enemy_list.remove(e)
                for b in bullet_list:
                    b.update(delta_time,hud_space)
                    if not b.active:
                        bullet_list.remove(b)
                for eb in enemy_bullet_list:
                    eb.update(delta_time,hud_space)
                    if not eb.active:
                        enemy_bullet_list.remove(eb)


                # print(enemy_list[0].player_direction)
                current_state = check_gameover_state(player_turret,current_state,game_state,explosion_frame_list)
                current_state = check_win_state(enemy_list,current_state,game_state)
                if current_state == game_state["game_over"] or current_state == game_state["game_won"]:
                    game_over_timer = pygame.time.get_ticks()


            for expl in explosion_list:
                expl.update(delta_time)
                if not expl.active:
                    explosion_list.remove(expl)


            # draw section
            for e in enemy_list:
                e.draw()
            for b in bullet_list:
                b.draw()
            player_turret.draw()

            for eb in enemy_bullet_list:
                eb.draw()

            for expl in explosion_list:
                expl.draw()



            pygame.display.update()

            if current_state == game_state["game_over"] or current_state == game_state["game_won"]:
                if pygame.time.get_ticks() > game_over_timer + game_over_wait_duration:
                    if current_state == game_state["game_over"]:
                        choice(girl_death_snd_list).play()
                    elif current_state == game_state["game_won"]:
                        choice(girl_miscellaneous_snd_list).play()
                    break

    if current_state == game_state["game_over"]:
        pygame.mixer_music.stop()
        pygame.mixer_music.unload()
        pygame.mixer_music.load("1918.mp3")
        pygame.mixer_music.play(loops=-1)   
        game_over_screen(game_over_screen_img,clock,screen,fps_cap)


    if current_state == game_state["game_won"]:
        pygame.mixer_music.stop()
        pygame.mixer_music.unload()
        pygame.mixer_music.load("funkyrobot.mp3")
        pygame.mixer_music.play(loops=-1)
        game_won_screen(win_screen_img,clock,screen,fps_cap)


if __name__ == "__main__":
    main()

    pygame.quit()
    exit()