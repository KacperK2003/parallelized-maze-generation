import random as rnd
import time
import multiprocessing

from app.models.generator import Generator
from app.models.cell import Cell

class ParallelBinaryTreeGenerator(Generator):
    def __init__(self, on_cell_updated_callback=None):
        super().__init__()
        self.on_cell_updated_callback = on_cell_updated_callback

    def generate(self, maze):
        num_processes = 28
        rows_per_proc = maze.rows // num_processes
        sections = [
            (i * rows_per_proc, (i + 1) * rows_per_proc if i < num_processes - 1 else maze.rows)
            for i in range(num_processes)
        ]

        queue = multiprocessing.Queue()
        processes = []

        for (start, end) in sections:
            p = multiprocessing.Process(
                target=self._process_section,
                args=(maze.rows, maze.columns, start, end, queue)
            )
            p.start()
            processes.append(p)

        active = len(processes)
        finished = 0

        while finished < active:
            try:
                msg = queue.get()
            except Exception:
                continue

            if msg == "DONE":
                finished += 1
                continue


            x, y, direction = msg
            if y >= maze.rows:
                continue

            cell = maze.grid[y][x]

            neighbor = None
            if direction == Cell.Direction.EAST:
                neighbor = maze.get_cells_east_neighbor(cell)
            elif direction == Cell.Direction.SOUTH:
                neighbor = maze.get_cells_south_neighbor(cell)
            if neighbor:
                neighbor.remove_wall(direction.opposite)

            if direction:
                cell.remove_wall(direction)

            if self.on_cell_updated_callback:
                self.on_cell_updated_callback(x, y)

            #time.sleep(0.001)

        for p in processes:
            p.join()

    @staticmethod
    def _process_section(rows, columns, start_row, end_row, queue):
        from app.models.cell import Cell

        for y in range(start_row, end_row + 1):
            for x in range(columns):
                if x >= columns - 1 and y >= rows - 1:
                    queue.put((x, y, None))

                possible_dirs = []
                if x < columns - 1:
                    possible_dirs.append(Cell.Direction.EAST)
                if y < rows - 1:
                    possible_dirs.append(Cell.Direction.SOUTH)

                if not possible_dirs:
                    continue

                direction = rnd.choice(possible_dirs)

                #time.sleep(0.005)

                queue.put((x, y, direction))

        queue.put("DONE")




# import concurrent.futures
# import random as rnd
# import time

# from app.models.generator import Generator

# class ParallelBinaryTreeGenerator(Generator):
#     def __init__(self, on_cell_updated_callback=None):
#         super().__init__()
#         self.on_cell_updated_callback = on_cell_updated_callback

#     def generate(self, maze):
#         num_threads = 7
#         rows_per_thread = maze.rows // num_threads
#         sections = []

#         for i in range(num_threads):
#             start_row = i * rows_per_thread
#             end_row = (i + 1) * rows_per_thread if i < num_threads - 1 else maze.rows
#             sections.append((start_row, end_row))

#         with concurrent.futures.ThreadPoolExecutor(max_workers=num_threads) as executor:
#             futures = [executor.submit(self._process_section, maze, start, end)
#                        for start, end in sections]
#             for _ in concurrent.futures.as_completed(futures):
#                 pass

#     def _process_section(self, maze, start_row, end_row):
#         for y in range(start_row, end_row + 1):
#             for cell in maze.grid[y]:
#                 if cell.x >= maze.columns - 1 and cell.y >= maze.rows - 1:
#                     if self.on_cell_updated_callback:
#                         self.on_cell_updated_callback(cell.x, cell.y)
#                 neighbors = []

#                 south = (maze.get_cells_south_neighbor(cell), cell.Direction.SOUTH)
#                 east = (maze.get_cells_east_neighbor(cell), cell.Direction.EAST)

#                 if south[0]:
#                     neighbors.append(south)
#                 if east[0]:
#                     neighbors.append(east)

#                 if neighbors:
#                     neighbor, direction = rnd.choice(neighbors)
#                     neighbor.remove_wall(direction.opposite)
#                     cell.remove_wall(direction)

#                     if self.on_cell_updated_callback:
#                         self.on_cell_updated_callback(cell.x, cell.y)

#                 time.sleep(0.01)