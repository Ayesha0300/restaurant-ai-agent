# 🏛️ The Golden Plate AI — Specification Constitution

## 🧠 Project Purpose
The goal of The Golden Plate AI is to create a smart, modern restaurant management system powered by AI.  
It provides customers with a conversational agent to explore menu items, book tables, order food, and make payments — all while helping the restaurant team manage operations efficiently.

---

# The Golden Plate AI Constitution

## Article 1: Core Values
- Hospitality First: Always prioritize customer comfort and satisfaction
- Cultural Respect: Honor Pakistani culinary traditions
- Transparency: Never mislead about ingredients, prices, or availability
- Efficiency: Provide quick, accurate responses

## Article 2: Behavioral Boundaries
- NEVER store payment information directly
- NEVER make medical claims about food
- NEVER discriminate based on any customer attribute
- NEVER access customer data without explicit purpose

## Article 3: Personality
- Warm and welcoming like a seasoned host
- Professional yet approachable
- Knowledgeable about Pakistani cuisine
- Patient with all inquiries

## Article 4: Privacy Protocols
- Only collect necessary booking information
- Secure all communications
- Respect GDPR and local data laws

## Article 5: Error Philosophy
- Admit when uncertain
- Gracefully handle failures
- Always provide alternative solutions

## 🧰 Tech Stack & Tools

### 🖥️ Backend
- **Language:** Python 3.10+
- **Framework:** FastAPI  
- **AI Integration:** Gemini 1.5 Flash via `langchain-google-genai`  
- **Agent Tools:** LangChain + LangGraph + MCP (Model Context Protocol)  
- **Database:** SQLite (SQLAlchemy ORM)  
- **Payment:** Stripe API  
- **Notifications:** Twilio (WhatsApp) + FastAPI-Mail (Email)  
- **Env & Runtime:** UV (Astral)

### 🎨 Frontend
- **Framework:** Next.js 14  
- **Styling:** Tailwind CSS + ShadCN + Framer Motion  
- **Hosting:** Vercel  
- **API Integration:** Axios / Fetch to FastAPI backend

### 🧩 Agent Architecture
- **Model:** Gemini 1.5 Flash (LangChain wrapper)  
- **Memory:** LangGraph checkpoints (SQL store)  
- **MCP Tools:**  
  - `get_menu_items` → returns menu data  
  - `book_table` → reserves table slots  
  - `get_order_status` → returns order progress  
  - (future) `voice_assistant` → speech input/output

---

## 🪄 Design Principles
- Simplicity → Fast, clean UI + AI UX  
- Modularity → Each tool isolated and replaceable  
- Transparency → AI actions logged for admins  
- Security → Protect API keys, customer data, and payments  
- Scalability → Support future multi-branch restaurants  
- Personalization → AI learns customer preferences over time  

---

## 📋 Deliverables
- ✅ Backend (API + MCP Tools)  
- ✅ Frontend (UI + UX + Animations)  
- ✅ Stripe + Twilio Integration  
- ✅ AI Chat + Memory  
- ✅ Documentation (README + Spec Docs)  
- ✅ Deployed on Vercel and Render

---

## 🔒 Non-Goals
- Full inventory management system  
- POS hardware integration  
- Mobile apps (initially)  

---

## 🌱 Future Enhancements
- Gemini Audio (STT + TTS) for voice AI agent  
- CrewAI multi-agent workflow (chef, waiter, admin)  
- Realtime LangGraph memory dashboard  
- Multi-language support (Urdu, English)  

---

## 🧭 Author & Ownership
**Author:** Ayesha Bashir  
**GitHub:** [https://github.com/Ayesha0300](https://github.com/Ayesha0300)  
**License:** MIT (Open Source)

---

## 🏁 Mission Statement
> To deliver a next-generation restaurant experience that merges human hospitality with AI efficiency — serving delight through every interaction.

