import pygame

pygame.init()
window = pygame.display.set_mode((1200, 400))

track = pygame.image.load("track6.png")
car = pygame.transform.scale(pygame.image.load("tesla.png"), (30, 60))

car_x, car_y = 150, 260
focal_distance = 25
cam_x_offset = 0
cam_y_offset = 0
direction = "up"
clock = pygame.time.Clock()
driving = True

while driving:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            driving = False

    cam_x, cam_y = car_x+15+cam_x_offset, car_y+cam_y_offset+15
    upper_pixel = window.get_at((cam_x, cam_y-focal_distance))[0]
    right_pixel = window.get_at((cam_x+focal_distance, cam_y))[0]
    down_pixel = window.get_at((cam_x, cam_y+focal_distance))[0]
    left_pixel = window.get_at((cam_x+focal_distance, cam_y))[0]
    print(upper_pixel, right_pixel, down_pixel, left_pixel)

    # turn
    if direction == "up" and upper_pixel != 255 and right_pixel == 255:
        direction = "right"
        car = pygame.transform.rotate(car, -90)
        cam_x_offset = 30
    elif direction == "right" and right_pixel != 255 and down_pixel == 255:
        direction = "down"
        car = pygame.transform.rotate(car, -90)
        car_x = car_x+30
        cam_x_offset=0
        cam_y_offset=30
    elif direction == "down" and down_pixel != 255 and left_pixel == 255:
        direction = "left"
        car = pygame.transform.rotate(car, 90)
        cam_y_offset=0
        cam_x_offset=30
        car_y = car_y+30
    elif direction == "left" and left_pixel != 255 and upper_pixel == 255:
        direction = "up"
        car = pygame.transform.rotate(car, 90)  
        car_x = car_x+30      
        cam_x_offset=0  

    # drive
    if direction == "up" and upper_pixel == 255:
        car_y -= 2
    if direction == "right" and right_pixel == 255: 
        car_x += 2
    if direction == "down" and down_pixel == 255: 
        car_y += 2
    if direction == "left" and left_pixel == 255: 
        car_x += 2

    window.blit(track, (0, 0))
    window.blit(car, (car_x, car_y))
    pygame.draw.circle(window, (30,255,30),(cam_x, cam_y), 5,5)
    pygame.display.update()
