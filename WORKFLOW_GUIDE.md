# Langflow Workflow Configuration Guide

This guide explains how to set up the complete AI Language Tutor workflow in Langflow.

## Workflow Overview

The system consists of two main workflows:

1. **Database Initialization Workflow** (One-time setup)
2. **Main Agent Workflow** (Interactive chat)

## Part 1: Database Initialization Workflow

This workflow is used once to set up the database and load initial vocabulary.

### Components Needed
- Upload Word File (custom component)

### Setup Steps

1. **Create New Flow**
   - Click "New Flow" in Langflow
   - Name it: "Database Setup"

2. **Add Upload Word File Component**
   - Click "Custom Component"
   - Copy code from `components/upload_word_file.py`
   - Paste and save

3. **Configure Component**
   - **Column Name**: `word`
   - **CSV File**: Upload `chinese_words.csv`

4. **Run**
   - Click the run button (▶️)
   - Verify output: "Success: Words loaded into database"

## Part 2: Main Agent Workflow

This is the interactive workflow where users chat with the AI tutor.

### Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    Main Agent Workflow                       │
└─────────────────────────────────────────────────────────────┘

    [Chat Input]
         │
         ▼
    [Main Agent] ──────────────┐
         │                     │ Tools
         │                     │
         │              ┌──────┴──────────┐
         │              │                 │
         │         [Add Word Tool]   [Story Agent]
         │              │                 │
         │              │          ┌──────┴─────┐
         │              │          │            │
         │              │     [Prompt]    [Word Loader]
         │              │          │            │
         │              │          └──────┬─────┘
         │              │                 │
         │              │                 │
         │              │          [Story LLM]
         │              │                 │
         │              └─────────────────┘
         │
         ▼
    [Chat Output]

    [Database: PostgreSQL]
         ▲
         │
    (All components
     connect here)
```

### Component Details

#### 1. Word Loader Component

**Purpose**: Fetches vocabulary from database

**Code Location**: `components/word_loader.py`

**Configuration**:
- No inputs required
- Automatically queries database
- Output: Comma-separated list of words

**How to Add**:
1. Click "Custom Component"
2. Paste code from `word_loader.py`
3. Save as "Word Loader"

---

#### 2. Story Generator Prompt

**Purpose**: Creates the story generation instruction

**Type**: Built-in Prompt component

**Configuration**:
```
Create a story in {language} using only words from the following list:

{words}

The story should be:
- Short (2-3 sentences)
- Simple and coherent
- Use natural grammar
```

**Parameters**:
- `{language}`: Set to "Chinese" (or your target language)
- `{words}`: Connect to Word Loader output

**How to Add**:
1. Drag "Prompt" from component list
2. Paste template above
3. Set language = "Chinese"
4. Connect Word Loader output to `{words}`

---

#### 3. Story Generator Agent

**Purpose**: Generates stories using loaded vocabulary

**Type**: Built-in Agent/LLM component

**Configuration**:
- **Model**: gpt-4
- **Input**: Connected from Story Generator Prompt
- **Temperature**: 0.7
- **API Key**: Your OpenAI key
- **Tool Mode**: ✅ Enabled (important!)

**Tool Configuration**:
- **Tool Name**: "generate_story"
- **Description**: "Use this tool to generate a reading story for the user based on their known vocabulary"

**How to Add**:
1. Drag "Agent" or "OpenAI" component
2. Connect prompt to input
3. Enable "Tool Mode" toggle
4. Configure description
5. Add API key

---

#### 4. Add Word Tool

**Purpose**: Allows agent to add new words to database

**Code Location**: `components/add_word_tool.py`

**Configuration**:
- Already in tool mode (set in code)
- Input: `word` (automatically provided by agent)
- Output: Success/error message

**How to Add**:
1. Click "Custom Component"
2. Paste code from `add_word_tool.py`
3. Save as "Add Word Tool"

---

#### 5. Main Agent

**Purpose**: Orchestrates user interactions and tool calling

**Type**: Built-in Agent component

**Configuration**:
- **Model**: gpt-4
- **Temperature**: 0.3 (lower for more consistent routing)
- **API Key**: Your OpenAI key

**System Prompt**:
```
You will help the user practice their language skills. You will either be asked to create a story or to add a new word to the vocabulary.

- If the user asks you to create a story, use the story generation tool.
- If the user asks you to add a word, use the word add tool.

When using a tool, your answer should just be the result from the tool and nothing else.

Be encouraging and supportive of the user's language learning journey.
```

**Tools Connected**:
1. Add Word Tool
2. Story Generator Agent

**How to Add**:
1. Drag "Agent" component
2. Add system prompt
3. Connect both tools to agent
4. Add API key

---

#### 6. Chat Input

**Purpose**: Receives user messages

**Type**: Built-in Chat Input component

**Configuration**:
- Default settings
- Connected to Main Agent input

**How to Add**:
1. Drag "Chat Input" component
2. Connect output to Main Agent

---

#### 7. Chat Output

**Purpose**: Displays agent responses

**Type**: Built-in Chat Output component

**Configuration**:
- Default settings
- Connected to Main Agent output

**How to Add**:
1. Drag "Chat Output" component
2. Connect Main Agent output to this component

---

## Connection Map

Here's the complete connection diagram:

```
Word Loader
    │
    ├─────> Story Prompt ({words} parameter)
                │
                └─────> Story Agent (input)
                            │
                            ├─────> Main Agent (tool connection)
                            │
Add Word Tool ──────────────┘
                            
Chat Input ─────────> Main Agent (input)
                            │
                            └─────> Chat Output (output)
```

## Step-by-Step Setup

### Phase 1: Build Story Generator

1. Add **Word Loader** component (custom)
2. Add **Prompt** component
   - Paste story generation template
   - Set language parameter
3. **Connect**: Word Loader → Prompt `{words}` parameter
4. Add **Agent/LLM** component (Story Agent)
   - Configure with GPT-4
   - Add API key
5. **Connect**: Prompt → Story Agent input
6. Enable **Tool Mode** on Story Agent
7. Set tool description: "Generate a story for language practice"

### Phase 2: Build Main Agent

8. Add **Main Agent** component
   - Configure with GPT-4
   - Add system prompt (see above)
   - Add API key
9. Add **Add Word Tool** component (custom)
10. **Connect**: Story Agent → Main Agent (as tool)
11. **Connect**: Add Word Tool → Main Agent (as tool)
12. Add **Chat Input** component
13. **Connect**: Chat Input → Main Agent input
14. Add **Chat Output** component
15. **Connect**: Main Agent output → Chat Output

### Phase 3: Test

16. Click **Playground** button
17. Test adding a word: "Add the word 你好 to my vocabulary"
18. Test story generation: "Create a story for me"
19. Verify story uses only known vocabulary

## Troubleshooting Connections

### Issue: Tool not being called

**Solution**:
- Verify Tool Mode is enabled
- Check tool description is clear
- Ensure API key is set

### Issue: Database connection error

**Solution**:
- Verify Docker containers are running
- Check database was initialized (Part 1)
- Restart containers if needed

### Issue: Story uses unknown words

**Solution**:
- Check Word Loader is fetching data
- Verify database has words loaded
- Review story generation prompt

## Testing Checklist

- [ ] Database initialization successful
- [ ] Words visible in database
- [ ] Chat interface accessible
- [ ] Can add new words via chat
- [ ] Can generate stories via chat
- [ ] Stories use only known vocabulary
- [ ] Error handling works properly

## Saving Your Workflow

1. Click **"Save"** button (top right)
2. Name it: "Language Tutor Main"
3. Export as JSON (optional backup)
   - Click menu → Export
   - Save `language_tutor.json`

## Advanced: Workflow JSON Export

You can share your workflow by exporting to JSON:

1. File → Export Flow
2. Share the JSON file
3. Others can import via: File → Import Flow

## Next Steps

After setup:
1. Customize the language and vocabulary
2. Adjust story generation parameters
3. Add more tools (translation, quiz, etc.)
4. Implement user authentication
5. Track learning progress

---

**Need help?** Check SETUP_GUIDE.md or troubleshooting section in README.md
