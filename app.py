import streamlit as st
import pandas as pd
import json
import os

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="AI Model Ranker", page_icon="🏆")

# --- CONFIGURATION ---
FILE_PATH = "chatbot_arena_conversations.json"

# --- PART 1: LOAD DATA (CACHED) ---
# We use this decorator so the app doesn't reload the huge file every time you type
@st.cache_data 
def load_data(file_path):
    if not os.path.exists(file_path):
        st.error(f"❌ File '{file_path}' not found! Put it in the same folder.")
        return None

    # Load JSON
    try:
        df = pd.read_json(file_path, orient='records')
    except ValueError:
        try:
            df = pd.read_json(file_path, lines=True)
        except ValueError:
            data = []
            with open(file_path, 'r', encoding='utf-8') as f:
                for line in f:
                    try:
                        data.append(json.loads(line))
                    except:
                        continue
            df = pd.DataFrame(data)

    # Extract user prompt
    def extract_prompt(conversation_data):
        try:
            if isinstance(conversation_data, list):
                return conversation_data[0]['content']
            else:
                import ast
                conv_list = ast.literal_eval(conversation_data)
                return conv_list[0]['content']
        except:
            return ""

    # Apply extraction
    df['user_prompt'] = df['conversation_a'].apply(extract_prompt)
    df = df[df['user_prompt'] != ""]
    return df

# --- PART 2: CLASSIFY TOPICS ---
# Note: In a real app, you might cache this too, but it's fast enough for now
def classify_topics(df):
    keywords = {
        "Coding": ["python", "java", "c++", "code", "script", "error", "bug", "function", "api", "html", "css", "react", "node"],
        "Math": ["math", "solve", "calculus", "algebra", "equation", "theorem", "geometry", "+", "=", "integral", "derivative"],
        "Creative Writing": ["poem", "story", "write", "essay", "song", "lyrics", "haiku", "novel", "plot", "chapter"],
        "General": [] 
    }

    def get_topic(text):
        text = str(text).lower()
        if any(word in text for word in keywords["Coding"]): return "Coding"
        if any(word in text for word in keywords["Math"]): return "Math"
        if any(word in text for word in keywords["Creative Writing"]): return "Creative Writing"
        return "General"

    df['topic'] = df['user_prompt'].apply(get_topic)
    return df

# --- PART 3: MAIN APP UI ---
def main():
    st.title("🏆 AI Model Ranker")
    st.write("Enter a topic to see which AI model wins the most battles.")

    # 1. Load Data
    with st.spinner("Loading 30,000+ conversations..."):
        df = load_data(FILE_PATH)
    
    if df is not None:
        # 2. Process Data (Classify)
        if 'topic' not in df.columns:
            df = classify_topics(df)

# --- PART 3: MAIN APP UI (FIXED) ---
def main():
    st.title("🏆 AI Model Ranker")
    st.write("Enter a topic to see which AI model wins the most battles.")

    # 1. Load Data
    with st.spinner("Loading 30,000+ conversations..."):
        df = load_data(FILE_PATH)
    
    if df is not None:
        # 2. Process Data (Classify)
        if 'topic' not in df.columns:
            df = classify_topics(df)

        # 3. Input Widget
        user_input = st.text_input("🔍 Enter a topic (e.g., 'python code', 'calculus problem', 'write a poem'):")

        if user_input:
            # Router Logic
            selected_topic = "General"
            if "code" in user_input.lower() or "python" in user_input.lower():
                selected_topic = "Coding"
            elif "math" in user_input.lower() or "calc" in user_input.lower():
                selected_topic = "Math"
            elif "writ" in user_input.lower() or "story" in user_input.lower():
                selected_topic = "Creative Writing"
            
            st.info(f"Detected Category: **{selected_topic}**")

            # 4. Ranking Logic
            topic_df = df[df['topic'] == selected_topic]
            
            if len(topic_df) > 0:
                # Calculate Stats
                model_stats = {}
                for index, row in topic_df.iterrows():
                    winner = row['winner']
                    models = [row['model_a'], row['model_b']]
                    
                    for model in models:
                        if model not in model_stats: model_stats[model] = {'wins': 0, 'battles': 0}
                        model_stats[model]['battles'] += 1
                        
                    if winner == 'model_a': model_stats[row['model_a']]['wins'] += 1
                    elif winner == 'model_b': model_stats[row['model_b']]['wins'] += 1

                # Format Results
                results = []
                for model, stats in model_stats.items():
                    if stats['battles'] > 5: # Min 5 battles
                        win_rate = (stats['wins'] / stats['battles']) * 100
                        results.append({
                            "Model Name": model,
                            "Raw Score": win_rate, # We keep this HIDDEN number for sorting
                            "Win Rate": f"{win_rate:.1f}%", # We show this TEXT to the user
                            "Total Battles": stats['battles']
                        })
                
                # Create DataFrame
                results_df = pd.DataFrame(results)
                
                # --- THE FIX IS HERE ---
                # Sort by the NUMBER ("Raw Score"), not the text
                results_df = results_df.sort_values(by="Raw Score", ascending=False).reset_index(drop=True)
                
                # Hide the ugly "Raw Score" column so user only sees the pretty one
                final_df = results_df[["Model Name", "Win Rate", "Total Battles"]]
                
                final_df.index += 1
                st.dataframe(final_df, use_container_width=True)
            else:
                st.warning("No data found for this topic.")