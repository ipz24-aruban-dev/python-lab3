from deep_translator import GoogleTranslator
from langdetect import detect, detect_langs

def TransLate(text: str, src: str, dest: str) -> str:
    try:
        translator = GoogleTranslator(source=src, target=dest)
        return translator.translate(text)
    except Exception as e:
        return f"Error: {str(e)}"

def LangDetect(text: str, set: str = "all") -> str:
    try:
        if set == "lang":
            return detect(text)
        elif set == "confidence":
            # langdetect повертає список об'єктів з ймовірностями
            probabilities = detect_langs(text)
            return str(probabilities[0].prob)
        else:
            probabilities = detect_langs(text)
            return f"Lang: {probabilities[0].lang}, Prob: {probabilities[0].prob}"
    except Exception as e:
        return f"Error: {str(e)}"

def CodeLang(lang: str) -> str:
    try:
        langs_dict = GoogleTranslator().get_supported_languages(as_dict=True)
        
        lang = lang.lower()
        
        if lang in langs_dict:
            return langs_dict[lang]
            
        for name, code in langs_dict.items():
            if code == lang:
                return name.capitalize()
                
        return "Language not found"
    except Exception as e:
        return f"Error: {str(e)}"

def LanguageList(out: str, text: str) -> str:
    try:
        langs_dict = GoogleTranslator().get_supported_languages(as_dict=True)
        
        header = f"{'N':<5} {'Language':<20} {'ISO-639 code':<15} {'Text':<30}"
        separator = "-" * 70
        result_lines = [header, separator]
        
        if out == "screen":
            print(header)
            print(separator)
        
        count = 1
        for name, code in langs_dict.items():
            try:
                translator = GoogleTranslator(source='auto', target=code)
                translated = translator.translate(text)
                line = f"{count:<5} {name.capitalize():<20} {code:<15} {translated:<30}"
                
                if out == "screen":
                    print(line)
                result_lines.append(line)
                count += 1
            except Exception:
                pass # Пропускаємо помилки перекладу окремих мов
                
        return "Ok"
    except Exception as e:
        return f"Error: {str(e)}"