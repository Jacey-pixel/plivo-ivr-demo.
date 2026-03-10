import os
from flask import Flask, request, Response

app = Flask(__name__)

# --- Configuration ---
BASE_URL = " 
PLACEHOLDER_NUMBER = os.environ.get("PLACEHOLDER_NUMBER", "") 
AUDIO_URL = "https://s3.amazonaws.com/plivocloud/music.mp3" 

@app.route('/ivr-menu', methods=['GET', 'POST'])
def ivr_menu():
    """Level 1: Language Selection"""
    xml = f"""
    <Response>
        <GetInput action="{BASE_URL}/process-language" method="POST" numDigits="1">
            <Speak>Welcome to Inspire Works. Press 1 for English. Press 2 for Spanish.</Speak>
        </GetInput>
    </Response>
    """
    return Response(xml, mimetype='text/xml')

@app.route('/process-language', methods=['POST'])
def process_language():
    """Level 2: Action Selection based on Language"""
    digit = request.form.get('Digits')
    
    if digit == '1':
        xml = f"""
        <Response>
            <GetInput action="{BASE_URL}/process-action" method="POST" numDigits="1">
                <Speak>You selected English. Press 1 to hear an audio message. Press 2 to connect to an associate.</Speak>
            </GetInput>
        </Response>
        """
    elif digit == '2':
        xml = f"""
        <Response>
            <GetInput action="{BASE_URL}/process-action" method="POST" numDigits="1">
                <Speak language="es-US">Seleccionó español. Presione 1 para escuchar un mensaje de audio. Presione 2 para conectarse con un asociado.</Speak>
            </GetInput>
        </Response>
        """
    else:
        xml = f"""
        <Response>
            <Speak>Invalid input.</Speak>
            <Redirect method="POST">{BASE_URL}/ivr-menu</Redirect>
        </Response>
        """
    return Response(xml, mimetype='text/xml')

@app.route('/process-action', methods=['POST'])
def process_action():
    """Level 2 Action: Play Audio or Dial"""
    digit = request.form.get('Digits')
    
    if digit == '1':
        xml = f"""
        <Response>
            <Play>{AUDIO_URL}</Play>
        </Response>
        """
    elif digit == '2':
        xml = f"""
        <Response>
            <Dial>
                <Number>{PLACEHOLDER_NUMBER}</Number>
            </Dial>
        </Response>
        """
    else:
        xml = f"""
        <Response>
            <Speak>Invalid input.</Speak>
            <Redirect method="POST">{BASE_URL}/ivr-menu</Redirect>
        </Response>
        """
    return Response(xml, mimetype='text/xml')

if __name__ == '__main__':
    app.run(port=5000, debug=True)