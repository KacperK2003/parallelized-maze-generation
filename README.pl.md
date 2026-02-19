# Parallelized Maze Generation
> 🇵🇱 Wersja polska | 🇬🇧 [See the English version](README.md)

## Autor
- Kacper Kozłowski ([@KacperK2003](https://github.com/KacperK2003))

## Opis
Projekt ma na celu porównywać działanie generowania labiryntów przy użyciu algorytmu drzewa binarnego (binary tree algorithm) w różnych konfiguracjach. 
Konfiguracje te to:
- uruchomienie algorytmu sekwencyjnie;
- uruchomienie algorytmu równolegle (wykorzystując pod procesy);
- uruchomienie algorytmu równolegle (wykorzystując wielowątkowość - UWAGA, w Pythonie wielowątkowość nie działa w pełni przez mechanizm GIL).

## Technologie
- **Język:** Python
- **Biblioteka UI:** PyQT6

## Uruchomienie projektu

### 1. Klonowanie repozytorium
```bash
git clone https://github.com/KacperK2003/parallelized-maze-generation.git
cd parallelized-maze-generation
```

### 2. Tworzenie i uruchomienie wirutalnego środowiska:
**Windows:**
```cmd
python -m venv .venv
.\.venv\Scripts\activate
```
Jeśli wyskoczy błąd ".venv\Scripts\Activate.ps1 cannot be loaded because running scripts is disabled on this system" należy wpisać komendę
```cmd
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
```

**Unix/macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instalowanie bibliotek:
```cmd
pip install -r .\requirements.txt
```

### 4. Uruchomienie projektu:
```cmd
python main.py
```

### 5. Zmiana ustawień projektu:
Niektóre ustawienia projektu można zmieniać poprzez zmianę wartości w pliku **globals.py**.

## Licencje
Kod źródłowy w tym repozytorium jest objęty licencją [**GPLv3**](LICENSE).

Zależności zewnętrzne:

| Biblioteka | Licencja                                           |
|------------|----------------------------------------------------|
| PyQT6      | [GPLv3](https://www.gnu.org/licenses/gpl-3.0.html) |