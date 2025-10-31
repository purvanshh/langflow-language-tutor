# Quick Setup Guide

This is a step-by-step guide to get the AI Language Tutor up and running.

## Prerequisites Checklist

- [ ] Docker Desktop installed and running
- [ ] OpenAI API key obtained
- [ ] Terminal/Command line access

## Setup Steps

### 1. Navigate to Project Directory

```bash
cd /Users/purvansh/Desktop/Projects/Portfolio-main/langflow-language-tutor
```

### 2. Create Environment File

```bash
cp .env.example .env
```

Then edit the `.env` file and add your OpenAI API key:
```
OPENAI_API_KEY=sk-your-actual-key-here
```

### 3. Start Docker Services

```bash
docker compose up -d
```

Wait for the services to start (usually 30-60 seconds).

### 4. Verify Services are Running

```bash
docker compose ps
```

You should see both `langflow` and `postgres` services running.

### 5. Access Langflow

Open your browser and go to: **http://localhost:7860**

## Building Your First Workflow

### Option 1: Manual Setup (Recommended for Learning)

Follow the detailed instructions in the main README.md file.

### Option 2: Quick Demo

1. In Langflow, click "New Custom Component"
2. Copy the code from `components/upload_word_file.py`
3. Save the component
4. Add the component to your canvas
5. Configure:
   - Column Name: `word`
   - Upload file: `chinese_words.csv`
6. Click the run button
7. Check output - should see "Success: Words loaded into database"

### Verify Database

```bash
docker exec -it langflow-language-tutor-postgres-1 psql -U langflow -d langflow
```

Then run:
```sql
SELECT COUNT(*) FROM words;
SELECT * FROM words LIMIT 5;
```

Type `\q` to exit.

## Common Issues

### Issue: Docker containers won't start

**Solution:**
```bash
# Stop all containers
docker compose down

# Remove volumes
docker compose down -v

# Start fresh
docker compose up -d
```

### Issue: Can't access Langflow UI

**Solution:**
1. Check if containers are running: `docker compose ps`
2. Check logs: `docker compose logs langflow`
3. Try restarting: `docker compose restart`

### Issue: Database connection failed

**Solution:**
1. Ensure postgres container is healthy: `docker compose ps`
2. Check database logs: `docker compose logs postgres`
3. Verify connection string in components matches docker-compose.yml

### Issue: OpenAI API errors

**Solution:**
1. Verify API key is correct in `.env`
2. Check API key has credits: https://platform.openai.com/account/usage
3. Ensure no extra spaces/quotes around the key

## Next Steps

After successful setup:

1. ✅ Create the remaining custom components
2. ✅ Build the story generator agent
3. ✅ Build the main language agent
4. ✅ Test the full workflow
5. ✅ Customize for your use case

## Getting Help

If you encounter issues:

1. Check the troubleshooting section in README.md
2. Review Docker logs: `docker compose logs`
3. Ensure all prerequisites are met
4. Check Langflow documentation: https://docs.langflow.org/

## Shutting Down

When you're done:

```bash
# Stop services but keep data
docker compose stop

# Stop and remove everything (including database data)
docker compose down -v
```

---

Happy learning! 🚀
