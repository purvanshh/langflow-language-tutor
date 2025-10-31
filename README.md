# AI Language Tutor - Langflow Agent Project

An intelligent AI agent built with Langflow that helps users practice reading skills in a new language by generating personalized stories based on their known vocabulary.

## 🎯 Project Overview

This project demonstrates the creation of a multi-component AI agent system using:
- **Langflow** - Low-code AI agent workflow builder
- **OpenAI GPT-4** - For natural language processing and story generation
- **PostgreSQL** - For vocabulary database management
- **Docker** - For containerized deployment
- **Python** - For custom component development

### Key Features

✨ **Personalized Story Generation**: Creates reading material using only words from your vocabulary
📚 **Vocabulary Management**: Add and track new words as you learn
🔄 **Multi-Agent Architecture**: Separate agents for story creation and word management
💾 **Database Integration**: Persistent storage of vocabulary using PostgreSQL
🎨 **Visual Workflow Design**: Intuitive drag-and-drop interface with Langflow

## 🏗️ Architecture

The system consists of four main custom components:

1. **Database Setup Component** (`upload_word_file.py`)
   - Initializes PostgreSQL database
   - Uploads vocabulary from CSV files
   - Creates word table with proper schema

2. **Add Word Tool** (`add_word_tool.py`)
   - AI agent tool for adding new words
   - Handles duplicate prevention
   - Provides user feedback

3. **Word Loader** (`word_loader.py`)
   - Retrieves vocabulary from database
   - Formats words for story generation
   - Connects database to AI agents

4. **Main Language Agent**
   - Routes user requests to appropriate tools
   - Manages conversation flow
   - Coordinates story generation and word addition

## 📋 Prerequisites

- **Docker Desktop** installed ([Download here](https://www.docker.com/products/docker-desktop))
- **OpenAI API Key** ([Get one here](https://platform.openai.com/api-keys))
- Basic knowledge of terminal/command line

## 🚀 Installation & Setup

### Step 1: Clone the Repository

```bash
cd /Users/purvansh/Desktop/Projects/Portfolio-main/langflow-language-tutor
```

### Step 2: Set Up Environment Variables

```bash
cp .env.example .env
```

Edit `.env` and add your OpenAI API key:
```
OPENAI_API_KEY=sk-your-actual-api-key-here
```

### Step 3: Start Docker Services

```bash
docker compose up -d
```

This will start:
- Langflow UI on `http://localhost:7860`
- PostgreSQL database on `localhost:5432`

### Step 4: Access Langflow

Open your browser and navigate to:
```
http://localhost:7860
```

## 🎨 Building the Workflow

### 1. Import Custom Components

In the Langflow UI:
1. Click "New Custom Component"
2. Copy and paste the code from each component file in `/components/`
3. Save each component

### 2. Create the Workflow

#### Database Setup Flow
- Add the **Upload Word File** component
- Configure:
  - Column Name: `word`
  - CSV File: Upload `chinese_words.csv`
- Run to initialize the database

#### Main Agent Flow
Create a new flow with these components:

**Story Generator Agent:**
- Add a **Prompt** component:
  ```
  Create a story in {language} using only words from the following list:
  
  {words}
  ```
- Add **Word Loader** component → connect to `{words}` parameter
- Set language parameter: `Chinese` (or your target language)
- Add **Agent** component (OpenAI GPT-4)
- Connect Prompt to Agent
- Enable "Tool Mode" on the Agent

**Main Agent:**
- Add **Chat Input** component
- Add **Agent** component (OpenAI GPT-4)
- Add **Add Word Tool** component → connect as tool
- Add **Story Generator Agent** → connect as tool
- Add **Chat Output** component
- Connect Chat Input → Main Agent → Chat Output

**Agent Prompt:**
```
You will help the user practice their language skills. You will either be asked to create a story or to add a new word to the vocabulary.

- If the user asks you to create a story, use the story generation tool.
- If the user asks you to add a word, use the word add tool.

When using a tool, your answer should just be the result from the tool and nothing else.
```

### 3. Configure OpenAI API Key

In each Agent component:
1. Click on the component
2. Find "OpenAI API Key" field
3. Paste your API key

## 💡 Usage Examples

### Initialize Vocabulary
```
User: Upload the vocabulary list
[Use Database Setup component with CSV file]
```

### Add New Words
```
User: Add the word "书" to my vocabulary
Agent: Successfully added word: 书
```

### Generate Stories
```
User: Create a short story for me
Agent: [Generates story using only known vocabulary]
```

### Example Interaction
```
User: Create a story about going to work
Agent: 今天早上我去工作。我很喜欢我的工作。我有好朋友。我们一起吃饭...

User: Add the word "电脑" to my vocabulary
Agent: Successfully added word: 电脑
```

## 📁 Project Structure

```
langflow-language-tutor/
├── components/
│   ├── upload_word_file.py      # Database initialization
│   ├── add_word_tool.py          # Add word functionality
│   └── word_loader.py            # Load words from DB
├── chinese_words.csv             # Sample vocabulary
├── docker-compose.yml            # Docker configuration
├── requirements.txt              # Python dependencies
├── .env.example                  # Environment template
└── README.md                     # This file
```

## 🛠️ Technical Stack

| Technology | Purpose |
|------------|---------|
| **Langflow** | Visual workflow builder & agent orchestration |
| **OpenAI GPT-4** | Natural language understanding & generation |
| **PostgreSQL** | Relational database for vocabulary storage |
| **Docker** | Containerization & easy deployment |
| **Python 3.10+** | Custom component development |
| **psycopg2** | PostgreSQL database adapter |

## 🎓 Skills Demonstrated

This project showcases:

- ✅ **AI Agent Development**: Multi-agent systems with tool use
- ✅ **Low-Code Development**: Langflow workflow design
- ✅ **Python Programming**: Custom component creation
- ✅ **Database Design**: PostgreSQL schema and operations
- ✅ **API Integration**: OpenAI API usage
- ✅ **Docker & DevOps**: Containerized application deployment
- ✅ **System Architecture**: Component-based design patterns

## 🔧 Customization

### Adding More Languages

Modify the story generator prompt:
```python
Create a story in {language} using only words from the following list:
```
Change `{language}` parameter to: Spanish, French, Japanese, etc.

### Expanding Vocabulary Storage

Modify the database schema in `upload_word_file.py`:
```python
CREATE TABLE IF NOT EXISTS words (
    word TEXT PRIMARY KEY,
    translation TEXT,
    difficulty_level INTEGER,
    date_added TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Adding More Tools

Create additional components for:
- Word translation lookup
- Vocabulary quizzes
- Pronunciation guides
- Grammar explanations

## 🐛 Troubleshooting

### Docker Issues
```bash
# Check if containers are running
docker ps

# View logs
docker compose logs -f

# Restart services
docker compose restart
```

### Database Connection Issues
```bash
# Access database directly
docker exec -it langflow-language-tutor-postgres-1 psql -U langflow -d langflow

# Check tables
\dt

# View words
SELECT * FROM words LIMIT 10;
```

### Component Not Loading
1. Check Python syntax in custom components
2. Ensure all imports are available
3. Restart Langflow container:
   ```bash
   docker compose restart langflow
   ```

## 📚 Learning Resources

- [Langflow Documentation](https://docs.langflow.org/)
- [OpenAI API Reference](https://platform.openai.com/docs/api-reference)
- [PostgreSQL Tutorial](https://www.postgresql.org/docs/current/tutorial.html)
- [Docker Getting Started](https://docs.docker.com/get-started/)

## 🚀 Future Enhancements

- [ ] Add speech-to-text for pronunciation practice
- [ ] Implement spaced repetition algorithm
- [ ] Create difficulty progression system
- [ ] Add multi-user support with authentication
- [ ] Export learning progress reports
- [ ] Mobile app interface
- [ ] Integration with language learning APIs

## 🙏 Acknowledgments

- Tutorial based on DataCamp's Langflow guide
- OpenAI for GPT-4 API
- Langflow team for the amazing framework

---

**⭐ If you found this project helpful, please consider giving it a star!**
