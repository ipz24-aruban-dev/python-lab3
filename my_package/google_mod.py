from googletrans import Translator, LANGUAGES

def TransLate(text: str, src: str, dest: str) -> str:
    try:
        translator = Translator()
        translation = translator.translate(text, src=src, dest=dest)
        return translation.text
    except Exception as e:
        return f"Error: {str(e)}"

def LangDetect(text: str, set: str = "all") -> str:
    try:
        translator = Translator()
        detection = translator.detect(text)
        
        if set == "lang":
            return detection.lang
        elif set == "confidence":
            return str(detection.confidence)
        else:
            return f"Lang: {detection.lang}, Confidence: {detection.confidence}"
    except Exception as e:
        return f"Error: {str(e)}"

def CodeLang(lang: str) -> str:
    lang = lang.lower()
    if lang in LANGUAGES:
        return LANGUAGES[lang].capitalize()
    
    for code, name in LANGUAGES.items():
        if name.lower() == lang:
            return code
            
    return "Language not found"

def LanguageList(out: str, text: str) -> str:
    translator = Translator()
    header = f"{'N':<5} {'Language':<20} {'ISO-639 code':<15} {'Text':<30}"
    separator = "-" * 70
    result_lines = [header, separator]
    
    print(header)
    print(separator)
    
    count = 1
    for code, name in LANGUAGES.items():
        try:
            translated = translator.translate(text, dest=code).text
            line = f"{count:<5} {name.capitalize():<20} {code:<15} {translated:<30}"
            
            if out == "screen":
                print(line)
            result_lines.append(line)
            count += 1
        except Exception as e:
            error_line = f"{count:<5} {name.capitalize():<20} {code:<15} Error"
            if out == "screen":
                print(error_line)
            result_lines.append(error_line)
            
    return "Ok"