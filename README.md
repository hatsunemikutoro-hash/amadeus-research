# Amadeus Research

Amadeus Research is a project born from the curiosity and passion of a *Steins;Gate* fan seeking to understand the neural behavior of a creature capable of communication. Its goal is to apply the knowledge acquired throughout this research to develop a personality replica based on observed traits and collected data, going far beyond what a single-prompt LLM can achieve.

## Architecture Overview

The LLM will serve as a **linguistic cortex**, responsible for directly answering questions based on a simple personality defined through a prompt, in this case, Makise Kurisu's personality.

**Internal engines** will be responsible for handling the remaining aspects of memory and the artificial brain's overall functionality.

### Semantic and Episodic Memory

Initially, the memory system will consist of two engines:

- **RAG-based engine:** Responsible for recording important information about who she is, including her personality traits, preferences, and interests.
- **Database-based engine:** Responsible for storing memories from previous conversations, alongside a set of tools that allow dynamic retrieval (e.g., searching by date).

The idea is to introduce a **memory expiration system**, in which less frequently accessed memories gradually fade away over time, similarly to the approach used in the `huodebing-alt/anima` project.

### Simulated Needs

We also intend to simulate physical and psychological needs that operate independently of the LLM's control. These needs will be governed by weighted values and gradual decay over time, with their states being stored and restored across sessions.

This is the initial scope of the project and will most likely evolve as the research progresses.

---

## How to Run: TERMINAL

1. Clone the repository:

```bash
git clone https://github.com/hatsunemikutoro-hash/amadeus-research.git
```

2. Install the dependencies (preferably inside a virtual environment):

```bash
pip install -r requirements.txt
```

3. Run `main.py`:

```bash
python main.py
```

## How to Run: DISCORD

1. Create a bot through the Discord Developer Portal and obtain its token.
2. Clone the repository and install the dependencies.
3. Create a `.env` file in the project root, outside the `/src` directory:

```env
DISCORD_TOKEN=YOUR_TOKEN
```

4. Run `gateway.py`:

```bash
python gateway.py
```
