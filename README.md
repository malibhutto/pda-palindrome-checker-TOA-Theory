# PDA Palindrome Checker

A Python GUI application that demonstrates Pushdown Automata (PDA) concepts by checking if strings are palindromes. Built with `ttkbootstrap` for a modern, beautiful interface.

## Features

- **Real-time palindrome checking** - Results update as you type
- **Two input modes**:
  - Standard mode: Accepts strings with characters 'a' and 'b'
  - Numeric mode: Accepts strings with digits 0-9
- **Visual stack animation** - Watch the PDA stack operations in real-time
- **History tracking** - Keep track of all checked strings and results
- **Export functionality** - Save results to a text file
- **Theme switching** - Toggle between dark (Superhero) and light (Flatly) themes
- **Cross-platform compatibility** - Works on Windows, macOS, and Linux
- **Sound effects** - Audio feedback on Windows systems

## Screenshots

The application features a clean, modern interface with:

- Input field for strings
- Mode selection radio buttons
- Real-time result display
- Animated stack operations
- History listbox
- Export and theme toggle buttons

## Installation

1. **Clone the repository:**

   ```bash
   git clone <your-repo-url>
   cd toa-project
   ```

2. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python palindrome_checker.py
   ```

## Requirements

- Python 3.7+
- ttkbootstrap
- tkinter (usually comes with Python)

## How It Works

The application implements a Pushdown Automata algorithm:

1. **Push Phase**: Push the first half of the string onto a stack
2. **Compare Phase**: Pop elements from the stack and compare with the second half
3. **Result**: If all comparisons match, the string is a palindrome

The process is animated step-by-step, showing each push and pop operation with visual feedback.

## Usage

1. **Select Mode**: Choose between Standard (a/b) or Numeric (0-9) input
2. **Enter String**: Type your string in the input field
3. **Watch Animation**: See the stack operations animated in real-time
4. **View Results**: Check if your string is a palindrome
5. **Export**: Save your checking history to a file
6. **Customize**: Toggle between dark and light themes

## Technical Details

- **GUI Framework**: ttkbootstrap (modern tkinter widgets)
- **Threading**: Uses threading for non-blocking animations
- **Platform Detection**: Automatically detects OS for sound compatibility
- **Error Handling**: Graceful error handling for file operations and sound
- **Performance**: High-precision timing measurements

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve this project.

## License

This project is open source and available under the MIT License.

## Author

Created as part of a Theory of Automata (TOA) project demonstrating PDA concepts.
