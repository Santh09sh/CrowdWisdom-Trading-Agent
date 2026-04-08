import os
from dotenv import load_dotenv
from openai import OpenAI
import market_data
import sentiment_scraper

# Load the secret keys
load_dotenv()

# Initialize OpenRouter client
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

def analyze_stock(stock_name):
    print(f"\n🧠 Initiating Trading Agent for {stock_name}...")
    
    # 1. Gather Data using our tools
    print("📊 Fetching market data (Smart Money)...")
    mkt_data = market_data.get_recent_bulk_deals(stock_name)    
    
    print(f"🎥 Scraping YouTube sentiment for {stock_name}...")
    # Notice how we pass the stock_name dynamically now!
    yt_data = sentiment_scraper.scrape_youtube_sentiment(f"{stock_name} share latest news", max_videos=100)
    
    # 2. Prepare the prompt for the AI Brain
    print("🤔 AI is analyzing data and calculating confidence scores...")
    
    # This is where we force the AI to use your advanced requested features!
    system_prompt = """
    You are an advanced quantitative trading AI framework. 
    Analyze the provided YouTube transcripts and Market Data.
    You must output your response EXACTLY in this requested Markdown format:
    
    ### Sentiment: [Bullish/Bearish/Neutral]
    **Confidence:** [X]%
    
    #### YouTube Sentiment Breakdown:
    - Bullish: [X]%
    - Bearish: [X]%
    - Neutral: [X]%
    
    #### Market Data Summary:
    - FII: [Extract from data]
    - DII: [Extract from data]
    
    #### Top Reasons (Smart Extraction):
    1. [Reason 1 based on YouTube text]
    2. [Reason 2 based on YouTube text]
    
    #### Creator Bias Tracking:
    - [Channel Name]: [Estimate historical accuracy/bias based on general knowledge]
    
    #### Explainable AI (Why this answer?):
    - [Brief explanation connecting the video sentiment to the market data]
    
    #### Risk Warning:
    - [Identify one key risk mentioned or implied]
    """
    
    user_prompt = f"Target Stock: {stock_name}\n\nMarket Data:\n{mkt_data}\n\nYouTube Data:\n{yt_data}"
    
    try:
        # 3. Call the LLM
        # THE FIX: This tells OpenRouter to automatically pick the best, currently active free model!
        response = client.chat.completions.create(
            model="openrouter/free", 
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ]
        )
        return response.choices[0].message.content
        
    except Exception as e:
        return f"❌ Error communicating with OpenRouter: {e}"

# Test the full pipeline!
# Test the full pipeline!
if __name__ == "__main__":
    final_analysis = analyze_stock("RELIANCE")
    
    print("\n" + "="*50)
    print("                 FINAL AI REPORT")
    print("="*50 + "\n")
    print(final_analysis)
    
    # -----------------------------------------
    # IMPLEMENTING THE FEEDBACK LEARNING LOOP
    # -----------------------------------------
    print("\n" + "-"*50)
    print("        🔄 FEEDBACK LEARNING LOOP")
    print("-"*50)
    
    feedback = input("Was this analysis accurate? (Y/N): ").strip().upper()
    
    if feedback == 'N':
        print("\nWhy was this analysis wrong? (Select an option)")
        print("1. Missing crucial market data")
        print("2. Incorrect sentiment extraction")
        print("3. Information is outdated")
        print("4. Other")
        
        reason_choice = input("Enter the number of the primary reason: ").strip()
        
        reasons = {
            "1": "Missing Data",
            "2": "Wrong Sentiment",
            "3": "Outdated Info",
            "4": "Other"
        }
        
        specific_reason = reasons.get(reason_choice, "Unknown")
        user_notes = input(f"Please provide brief notes on what to correct ({specific_reason}): ")
        
        print(f"\n✅ Feedback logged for future fine-tuning:")
        print(f"Error Type: {specific_reason}")
        print(f"User Note: {user_notes}")
        
        # In a production system, you would append this to a database (like Supabase or MongoDB) 
        # to fine-tune the LLM or adjust the system prompt weights later.
        with open("feedback_log.txt", "a") as f:
            f.write(f"\nStock: RELIANCE | Error: {specific_reason} | Note: {user_notes}")
            
    else:
        print("\n✅ Perfect! Model confidence verified.")