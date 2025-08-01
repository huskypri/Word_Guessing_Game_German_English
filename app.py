from flask import Flask, render_template, request, jsonify, session
import pandas as pd
import random
import os

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Needed for session

# Path to the chapters Excel file
excel_path = os.path.join(os.path.dirname(__file__), 'German-English-chapters.xlsx')

# Load all sheet names (topics)
def get_topics():
    xl = pd.ExcelFile(excel_path, engine='openpyxl')
    return xl.sheet_names

def load_vocabulary(sheet_name):
    df = pd.read_excel(excel_path, sheet_name=sheet_name, engine='openpyxl')
    return df.to_dict('records')

@app.route('/')
def welcome():
    return render_template('welcome.html')

@app.route('/topics')
def topics():
    topics = get_topics()
    return render_template('topics.html', topics=topics)

@app.route('/set-topic', methods=['POST'])
def set_topic():
    print("Received form data:", request.form)  # Debug print
    topic = request.form.get('topic')
    mode = request.form.get('mode', 'easy')
    
    print(f"Processing topic: {topic}, mode: {mode}")  # Debug print
    
    if not topic:
        return jsonify({'success': False, 'error': 'No topic selected'})
    
    try:
        available_topics = get_topics()
        print(f"Available topics: {available_topics}")  # Debug print
        
        if topic not in available_topics:
            return jsonify({'success': False, 'error': f'Invalid topic: {topic}'})
        
        session['selected_topic'] = topic
        session['mode'] = mode
        
        print(f"Session data: {dict(session)}")  # Debug print
        return jsonify({'success': True})
    except Exception as e:
        print(f"Error setting topic: {str(e)}")
        return jsonify({'success': False, 'error': f'Server error: {str(e)}'})

@app.route('/game')
def game():
    # Check if topic is selected
    topic = session.get('selected_topic')
    if not topic:
        # If no topic is selected, redirect to topics page
        return render_template('topics.html', topics=get_topics(), error="Please select a topic first")
    return render_template('index.html', selected_topic=topic)

@app.route('/get-word', methods=['GET'])
def get_word():
    topic = session.get('selected_topic')
    if not topic:
        return jsonify({'error': 'No topic selected'})
    vocabulary = load_vocabulary(topic)
    if not vocabulary:
        return jsonify({'error': 'No vocabulary loaded'})
        
    current_word = random.choice(vocabulary)
    session['current_word'] = current_word
    mode = session.get('mode', 'easy')
    
    # Handle verb topics
    if 'verb' in topic.lower():
        response = {'is_verb': True}
        if mode == 'easy':
            response['word'] = current_word['German']
        else:  # hard mode
            response['word'] = current_word.get('English', '')
        
        response.update({
            'english': current_word.get('English', ''),
            'present': current_word.get('Present', ''),
            'past': current_word.get('Past', ''),
            'past_perfect': current_word.get('Past Perfect', ''),
            'german_sentence': current_word.get('German Sentence', ''),
            'english_sentence': current_word.get('English Sentence', '')
        })
        return jsonify(response)
    
    # Handle non-verb topics
    if mode == 'easy':
        # Show (Article) German Word if Article exists
        article = current_word.get('Article', '').strip()
        german = current_word.get('German', '').strip()
        display_word = f"({article}) {german}" if article else german
        return jsonify({'word': display_word, 'is_verb': False, 'mode': 'easy'})
    else:
        # Hard mode: show English, user must guess German+article
        english = current_word.get('English', '').strip()
        return jsonify({
            'word': english,
            'is_verb': False,
            'mode': 'hard',
            'german': current_word.get('German', ''),
            'article': current_word.get('Article', '')
        })

@app.route('/check-answer', methods=['POST'])
def check_answer():
    current_word = session.get('current_word')
    topic = session.get('selected_topic')
    if not current_word:
        return jsonify({'error': 'No word selected'})
        
    user_answer = request.json.get('answer', '').strip().lower()
    reveal = request.json.get('reveal', False)
    mode = session.get('mode', 'easy')
    
    # Handle verb topics
    if 'verb' in topic.lower():
        if mode == 'easy':
            # In easy mode, show German word, user guesses English
            correct_answer = current_word['English']
        else:
            # In hard mode, show English word, user guesses German
            correct_answer = current_word['German']
            
        options = [opt.strip().lower() for opt in str(correct_answer).split('/')]
        is_correct = user_answer in options
        
        response = {
            'correct': is_correct,
            'is_verb': True,
            'matched_option': user_answer if is_correct else None
        }
        
        if reveal or is_correct:
            response.update({
                'present': current_word.get('Present', ''),
                'past': current_word.get('Past', ''),
                'past_perfect': current_word.get('Past Perfect', ''),
                'german_sentence': current_word.get('German Sentence', ''),
                'english_sentence': current_word.get('English Sentence', '')
            })
            
        if reveal and not is_correct:
            response['answer'] = correct_answer
            
        return jsonify(response)
    
    # Handle non-verb topics
    if mode == 'easy':
        # Easy mode: show German, guess English
        correct_answer = current_word['English']
        options = [opt.strip().lower() for opt in str(correct_answer).split('/')]
        is_correct = user_answer in options
        
        response = {
            'correct': is_correct,
            'is_verb': False,
            'matched_option': user_answer if is_correct else None
        }
        
        if reveal and not is_correct:
            response['answer'] = correct_answer
            
    else:
        # Hard mode: show English, guess German with article
        article = current_word.get('Article', '').strip()
        german = current_word.get('German', '').strip()
        correct = f"{article} {german}".strip() if article else german
        
        # Accept answer with or without article
        user = user_answer.replace('(', '').replace(')', '').strip()
        corrects = [correct.lower()]
        if article:
            corrects.append(german.lower())
            
        is_correct = user.lower() in corrects
        response = {
            'correct': is_correct,
            'is_verb': False,
            'matched_option': user if is_correct else None
        }
        
        if reveal and not is_correct:
            response['answer'] = correct
            
    return jsonify(response)

if __name__ == '__main__':
    app.run(debug=True)
