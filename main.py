import pygame
import random
import math
pygame.init()

class DrawInformation:
    BLACK = (0, 0, 0)
    WHITE = (255, 255, 255)
    RED = (255, 0, 0)
    GREEN = (0, 255, 0)
    BLUE = (0, 0, 255)
    PURPLE = (128, 0, 128)
    ORANGE = (255, 165, 0)
    GREY = (128, 128, 128)
    BACKGROUND_COLOR = WHITE

    FONT = pygame.font.SysFont("Times Roman", 30)
    LARGE_FONT = pygame.font.SysFont("Times Roman", 40)

    GRADIENTS = [
     (0, 255, 0),
    (128, 0, 128),
    (255, 165, 0)

   ]

    SIDE_PAD = 100

    TOP_PAD = 50

    def __init__(self, width, height, lst):
        self.width = width
        self.height = height

        self.window = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Sorting Algorithm Visualization")
        self.set_list(lst)

    def set_list(self, lst):
        self.lst = lst
        self.min_value = min(lst)
        self.max_value = max(lst)

        self.block_width = round(self.width - self.SIDE_PAD)/len(lst)
        self.block_height = math.floor((self.height - self.TOP_PAD)/(self.max_value - self.min_value))
        self.start_x = self.SIDE_PAD//2

def draw(draw_info,algo_name, ascending ):

    draw_info.window.fill(draw_info.BACKGROUND_COLOR)
    controls = draw_info.FONT.render("R - Reset | SPACE - Start Sorting | A - Ascending | D - Descending", 1, draw_info.BLACK)
    draw_info.window.blit(controls, (draw_info.width//2 - controls.get_width()/2, 5))

    sorting = draw_info.FONT.render("I - Insertion Sort | B - Bubble Sort, draw_info.GREEN", 1, draw_info.BLUE)
    draw_info.window.blit(sorting, (draw_info.width // 2 - sorting.get_width()/2, 35))

    draw_list(draw_info)
    pygame.display.update()

def draw_list(draw_info, color_positions = {}, clear_bg=False):
    lst = draw_info.lst

    if clear_bg:
        clear_rect = (draw_info.SIDE_PAD//2, draw_info.TOP_PAD, draw_info.width - draw_info.SIDE_PAD, draw_info.height - draw_info.TOP_PAD)
        pygame.draw.rect(draw_info.window, draw_info.BACKGROUND_COLOR, clear_rect)
    for i, val in enumerate(lst):

        x = draw_info.start_x + i*draw_info.block_width
        y = draw_info.height - (val-draw_info.min_value)* draw_info.block_height

        color = draw_info.GRADIENTS[i % 3]
        pygame.draw.rect(draw_info.window, color, (x,y, draw_info.block_width, draw_info.height))

    if clear_bg:
        pygame.display.update()

def generate_starting_list(n, min_value, max_value):
    lst = []
    for _ in range(n):
        val = random.randint(min_value, max_value)
        lst.append(val)
    return lst

def bubble_sort(draw_info, ascending = True):
    lst = draw_info.lst
    for i in range(len(lst)-1):
        for j in range(len(lst)-i-1):
            num1 = lst[j]
            num2 = lst[j+1]

            if (num1 > num2 and ascending) or (num1 < num2 and not ascending):
                lst[j], lst[j+1] = lst[j+1], lst[j]
                draw_list(draw_info, {j:draw_info.GREEN, j+1:draw_info.RED}, True)

                yield True

    return lst
def insertion_sort(draw_info, ascending = True):
    lst = draw_info.lst
    for i in range(1, len(lst)):
        current = lst[i]

        while True:
            ascending_sort = i>0 and lst[i-1] > current and ascending
            ascending_sort = i > 0 and lst[i-1] < current and not ascending

        if not ascending_sort and not ascending:
            break

        lst[i] = lst[i-1]
        i = i-1
        lst[i] = current
        draw_list(draw_info, {i:draw_info.GREEN, i+1:draw_info.RED},True)
        yield True
    return lst

def main():
    run =True
    clock = pygame.time.Clock()

    n = 50
    min_value = 0
    max_value = 100

    lst = generate_starting_list(n, min_value, max_value)
    draw_info =DrawInformation(800, 600, lst)
    sorting = False
    ascending = True

    sorting_algorithm = bubble_sort
    sorting_algo_name = "Bubble Sort"
    sorting_algorithm_generator = None


    while run:
       # clock.tick(120)

        if sorting:
            try:
                next(sorting_algorithm_generator)
            except StopIteration:
                sorting = False
        else:
            draw(draw_info, sorting_algo_name, ascending)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            if event.type != pygame.KEYDOWN:
                continue


            if  event.key == pygame.K_r:
                lst = generate_starting_list(n, min_value, max_value)
                draw_info.set_list(lst)
                sorting = False

            elif event.key == pygame.K_SPACE and sorting == False:
                sorting = True
                sorting_algorithm_generator = sorting_algorithm(draw_info, ascending=True)
            elif event.key == pygame.K_a and not sorting:
                ascending = True
            elif event.key == pygame.K_SPACE and not sorting:
                ascending = True
            elif event.key == pygame.K_i and not sorting:
                sorting_algorithm = insertion_sort
                sorting_algorithm = "Insertion Sort"
            elif event.key == pygame.K_b and not sorting:
                sorting_algorithm = bubble_sort
                sorting_algorithm = "Bubble Sort"

    pygame.quit()

if __name__ == '__main__':
    main()
