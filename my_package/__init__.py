import sys

if sys.version_info >= (3, 13):
    import types
    import email.message

    # Створюємо фейковий модуль
    mock_cgi = types.ModuleType("cgi")

    # Додаємо функцію parse_header, яку шукає бібліотека
    def parse_header(line):
        if line is None:
            return "", {}
        m = email.message.Message()
        m['content-type'] = line
        params = m.get_params()
        if params is None:
            params = []
        return m.get_content_type(), dict(params)

    mock_cgi.parse_header = parse_header
    
    # Реєструємо модуль у системі
    sys.modules["cgi"] = mock_cgi
# ------------------------------------------------

NAME = "TextTranslation"
AUTHOR = "Рубан Анатолій Олександрович ІПЗ-22008б"