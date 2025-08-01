# German Word Guessing Game 🇩🇪

An interactive and modern web-based game designed to make learning German vocabulary fun and engaging. Perfect for German language learners of all levels!

## 🎮 How to Play

1. **Choose Your Learning Path**
   - Select from diverse topic categories:
     - Countries & Geography 🌍
     - Human Body & Health 🧬
     - Actions & Daily Activities 🏃
     - Society & Relationships 👥
     - Language & Communication 💬
     - Daily Life & Routines 🏠
     - Business & Work 💼
     - Arts & Interests 🎨
     - Public & Civic Life 🏛️
     - Nature & Environment 🌳
     - Technology & Modern Life 💻
   - Use "Surprise Me!" for random topics!

2. **Select Your Difficulty**
   - **Easy Mode** (For Beginners):
     - Shows word length hints
     - More forgiving scoring
     - Helpful hints available
     - Perfect for building confidence
   - **Hard Mode** (For Advanced):
     - No word length hints
     - Stricter scoring system
     - Limited hints
     - Greater challenge

3. **Game Mechanics**
   - View the English word/phrase
   - Type your German translation
   - Get instant feedback
   - Learn from mistakes
   - Track your progress
   - Build your vocabulary

## ✨ Key Features

- **Topic-Based Learning**: Organized by themes for better context
- **Dual Difficulty Modes**: Adapt to your skill level
- **Dark/Light Theme**: Comfortable viewing options
- **Smart Search**: Find specific topics easily
- **Progress Tracking**: Monitor your improvement
- **Modern Interface**: Clean, responsive design
- **Instant Feedback**: Learn as you play
- **Hint System**: Get help when stuck

## 🚀 Getting Started

### Prerequisites
```
Python 3.x
Flask
pandas
openpyxl
```

### Quick Start
1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Launch the game:
```bash
python launcher.py
```

3. The game opens automatically in your browser at `http://127.0.0.1:5000`

## 📚 Learning Tips

1. **Start Simple**
   - Begin with Easy mode
   - Focus on one topic at a time
   - Use hints when needed

2. **Regular Practice**
   - Play daily for best results
   - Review missed words
   - Challenge yourself gradually

3. **Advanced Learning**
   - Switch to Hard mode
   - Mix different topics
   - Time your responses

## ⚙️ Customization

### Adding New Vocabulary
Edit the vocabulary files:
- `German-English.xlsx` (Main vocabulary)
- `German-English-extended.xlsx` (Extended vocabulary)
- `German-English-chapters.xlsx` (Chapter-specific words)

File format:
```
German | English
-------|--------
Haus   | house
```

### Topic Categories
Topics are organized by:
- Difficulty level
- Theme relevance
- Usage frequency

## 🔧 Technical Setup

### File Structure
```
Game/
├── app.py              # Main application
├── launcher.py         # Auto-launch script
├── requirements.txt    # Dependencies
├── static/            
│   └── topic_icons.js  # UI elements
├── templates/          # HTML views
└── data/              # Vocabulary files
```

### Configuration Options
- Vocabulary sources
- UI preferences
- Game settings
- Difficulty parameters

## 🤝 Contributing

We welcome:
- Bug reports
- Feature suggestions
- Vocabulary additions
- UI improvements
- Documentation updates

## 📝 License

This project is open-source under the MIT License.

---

Made with ❤️ for German language learners | [Report Issues](https://github.com/yourusername/german-word-game/issues)
