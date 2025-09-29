
import pyttsx3
import os

hello = "Hello,what do you want to speak."
engine = pyttsx3.init()
engine.say(hello)
engine.runAndWait()
print('**********************************************************')
while True:
    text = input('enter the text: ')
    
    if(text=='0'):
        os.system(f'powershell -Command "Add-Type –AssemblyName System.Speech; ' 
                  f'(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak(\'BY BY Shubham\')"')
        
        break
    
    os.system(f'powershell -Command "Add-Type –AssemblyName System.Speech; ' 
          f'(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak(\'{text}\')"')
