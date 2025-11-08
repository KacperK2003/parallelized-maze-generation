import concurrent.futures
import random as rnd
import time

from app.models.generator import Generator

class ParallelBinaryTreeGenerator(Generator):
    def __init__(self, on_cell_updated_callback=None):
        super().__init__()
        self.on_cell_updated_callback = on_cell_updated_callback

    def generate(self, maze):
        num_threads = 7
        rows_per_thread = maze.rows // num_threads
        sections = []

        for i in range(num_threads):
            start_row = i * rows_per_thread
            end_row = (i + 1) * rows_per_thread if i < num_threads - 1 else maze.rows
            sections.append((start_row, end_row))

        with concurrent.futures.ThreadPoolExecutor(max_workers=num_threads) as executor:
            futures = [executor.submit(self._process_section, maze, start, end)
                       for start, end in sections]
            for _ in concurrent.futures.as_completed(futures):
                pass

    def _process_section(self, maze, start_row, end_row):
        for y in range(start_row, end_row + 1):
            for cell in maze.grid[y]:
                if cell.x >= maze.columns - 1 and cell.y >= maze.rows - 1:
                    if self.on_cell_updated_callback:
                        self.on_cell_updated_callback(cell.x, cell.y)
                neighbors = []

                south = (maze.get_cells_south_neighbor(cell), cell.Direction.SOUTH)
                east = (maze.get_cells_east_neighbor(cell), cell.Direction.EAST)

                if south[0]:
                    neighbors.append(south)
                if east[0]:
                    neighbors.append(east)

                if neighbors:
                    neighbor, direction = rnd.choice(neighbors)
                    neighbor.remove_wall(direction.opposite)
                    cell.remove_wall(direction)

                    if self.on_cell_updated_callback:
                        self.on_cell_updated_callback(cell.x, cell.y)

                    #PROBLEM: Liczy poprawnie, więc w ostatnich jest faktycznie usuwana ściana z sąsiada ale się to nie odświerza!!!

                time.sleep(0.01)

"""class ParallelBinaryTreeGenerator(Generator):
    def __init__(self, on_cell_updated_callback=None):
        super().__init__()
        self.on_cell_updated_callback = on_cell_updated_callback

    def generate(self, maze):
        rows = maze.rows
        with concurrent.futures.ThreadPoolExecutor() as executor:
            futures = [executor.submit(self._process_row, maze, y) for y in range(rows)]
            for f in concurrent.futures.as_completed(futures):
                pass  # ewentualnie loguj progres

    def _process_row(self, maze, y):
        for cell in maze.grid[y]:
            neighbors = []

            south = (maze.get_cells_south_neighbor(cell), cell.Direction.SOUTH)
            east = (maze.get_cells_east_neighbor(cell), cell.Direction.EAST)

            if south[0]:
                neighbors.append(south)
            if east[0]:
                neighbors.append(east)

            if neighbors:
                neighbor, direction = rnd.choice(neighbors)
                neighbor.remove_wall(direction.opposite)
                cell.remove_wall(direction)

                if self.on_cell_updated_callback:
                    self.on_cell_updated_callback(cell.x, cell.y)
                    self.on_cell_updated_callback(neighbor.x, neighbor.y)

            time.sleep(0.01)"""