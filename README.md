# Parallelized Maze Generation
> 🇬🇧 English version | 🇵🇱 [Zobacz polska wersję](README.pl.md)

## Author
- Kacper Kozłowski ([@KacperK2003](https://github.com/KacperK2003))

## Project Description
The project aims to compare the performance of maze generation using the Binary Tree algorithm under different configurations.
These configurations are:
- running the algorithm sequentially;
- running the algorithm in parallel using subprocesses;
- running the algorithm in parallel using multithreading (NOTE: in Python, multithreading does not work fully due to the GIL mechanism).

## Technologies
- **Programming Language:** Python
- **UI Library:** PyQT6

## Running the project

### 1. Cloning the repository
```bash
git clone https://github.com/KacperK2003/parallelized-maze-generation.git
cd parallelized-maze-generation
```

### 2. Creating and running the virtual environment:
**Windows:**
```cmd
python -m venv .venv
.\.venv\Scripts\activate
```
If there is the error ".venv\Scripts\Activate.ps1 cannot be loaded because running scripts is disabled on this system" use 
```cmd
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
```

**Unix/macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Installing the libraries:
```cmd
pip install -r .\requirements.txt
```

### 4. Running the project:
```cmd
python main.py
```

### 5. Changing the settings of the project:
Some settings can be changed by changing values in the **globals.py** file.

## Licensing
The source code in this repository is licensed under the [**GPLv3** License](LICENSE).

External dependencies:

| Library | License                                            |
|---------|----------------------------------------------------|
| PyQT6   | [GPLv3](https://www.gnu.org/licenses/gpl-3.0.html) |