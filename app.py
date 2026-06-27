import json, os, sys, time, urllib.request

BOT_TOKEN = '8888615018:AAEWygnR_cG43dHx6jKyn8grXlD9zz0_NYE'
API = 'https://api.telegram.org/bot' + BOT_TOKEN + '/'

def tg(method, data):
    payload = json.dumps(data).encode()
    for i in range(5):
        try:
            req = urllib.request.Request(API + method, data=payload, headers={'Content-Type': 'application/json'}, method='POST')
            with urllib.request.urlopen(req, timeout=20) as r:
                r.read()
            return
        except Exception as e:
            sys.stderr.write('TGA ' + method + ' #' + str(i+1) + ': ' + str(e) + '\n')
            if i < 4:
                time.sleep(3 + i * 2)

def application(environ, start_response):
    if environ['REQUEST_METHOD'] == 'POST':
        cl = int(environ.get('CONTENT_LENGTH', 0))
        if cl:
            body = json.loads(environ['wsgi.input'].read(cl).decode())
            msg = body.get('message', {})
            cb = body.get('callback_query')
            if cb:
                cid = cb['message']['chat']['id']
                mid = cb['message']['message_id']
                d = cb['data']
                if d == 'gmail_info':
                    tg('editMessageText', {'chat_id': cid, 'message_id': mid, 'text': 'https://behindtheemail.com/'})
                    tg('answerCallbackQuery', {'callback_query_id': cb['id']})
                elif d == 'num_info':
                    tg('editMessageText', {'chat_id': cid, 'message_id': mid, 'text': '@GC_FreeBot'})
                    tg('answerCallbackQuery', {'callback_query_id': cb['id']})
                elif d == 'ip_logger':
                    tg('editMessageText', {'chat_id': cid, 'message_id': mid, 'text': 'https://iplogger.org'})
                    tg('answerCallbackQuery', {'callback_query_id': cb['id']})
                elif d == 'ip_lookup':
                    tg('editMessageText', {'chat_id': cid, 'message_id': mid, 'text': 'https://whatismyipaddress.com/ip-lookup'})
                    tg('answerCallbackQuery', {'callback_query_id': cb['id']})
                elif d == 'truecaller':
                    tg('editMessageText', {'chat_id': cid, 'message_id': mid, 'text': '@Truecallertobot'})
                    tg('answerCallbackQuery', {'callback_query_id': cb['id']})
                elif d == 'hack_bot':
                    tg('editMessageText', {'chat_id': cid, 'message_id': mid, 'text': '@VIP_H3bot'})
                    tg('answerCallbackQuery', {'callback_query_id': cb['id']})
                elif d == 'tiktok_info':
                    tg('editMessageText', {'chat_id': cid, 'message_id': mid, 'text': '@tiktokinfobot'})
                    tg('answerCallbackQuery', {'callback_query_id': cb['id']})
                elif d == 'caller_site':
                    tg('editMessageText', {'chat_id': cid, 'message_id': mid, 'text': 'https://caller-uegx.vercel.app'})
                    tg('answerCallbackQuery', {'callback_query_id': cb['id']})
                elif d == 'hack_power':
                    tg('editMessageText', {'chat_id': cid, 'message_id': mid, 'text': '@hackfreeusrbot'})
                    tg('answerCallbackQuery', {'callback_query_id': cb['id']})
                return
            if msg.get('text') == '/start':
                cid = msg['chat']['id']
                txt = '\U0001f916 \u0628\u0648\u062a \u0645\u062a\u062e\u0635\u0635 \u0641\u064a \u062c\u0645\u0639 \u0627\u0644\u0645\u0639\u0644\u0648\u0645\u0627\u062a \u0648\u0627\u0644\u0627\u062e\u062a\u0631\u0627\u0642\n\n\u0627\u062e\u062a\u0631 \u0645\u0646 \u0627\u0644\u0623\u062f\u0648\u0627\u062a \u0627\u0644\u062a\u0627\u0644\u064a\u0629:'
                kb = {'inline_keyboard': [
                    [{'text': '\U0001f4e7 \u0628\u062d\u062b \u0639\u0646 \u0627\u064a\u0645\u064a\u0644', 'callback_data': 'gmail_info'}],
                    [{'text': '\U0001f539 \u0628\u062d\u062b \u0639\u0646 \u0631\u0642\u0645', 'callback_data': 'num_info'}],
                    [{'text': '\U0001f310 \u062c\u0644\u0628 IP \u0639\u0628\u0631 \u0631\u0627\u0628\u0637', 'callback_data': 'ip_logger'}],
                    [{'text': '\U0001f50d \u062c\u0644\u0628 \u0645\u0639\u0644\u0648\u0645\u0627\u062a \u0627\u0644 IP', 'callback_data': 'ip_lookup'}],
                    [{'text': '\U0001f464 \u062c\u0644\u0628 \u0627\u0633\u0645 \u0645\u0627\u0644\u0643 \u0627\u0644\u0631\u0642\u0645', 'callback_data': 'truecaller'}],
                    [{'text': '\U0001f4f1 \u062c\u0644\u0628 \u0645\u0639\u0644\u0648\u0645\u0627\u062a \u064a\u0648\u0632\u0631 TikTok', 'callback_data': 'tiktok_info'}],
                    [{'text': '\U0001f50d \u0645\u0648\u0642\u0639 \u062c\u0644\u0628 \u0645\u0639\u0644\u0648\u0645\u0627\u062a \u0627\u0644\u0631\u0642\u0645', 'callback_data': 'caller_site'}],
                    [{'text': '\U0001f5e1 \u0628\u0648\u062a \u0627\u062e\u062a\u0631\u0627\u0642 \u0645\u062c\u0627\u0646\u064a', 'callback_data': 'hack_bot'}],
                    [{'text': '\U0001f4a5 \u0628\u0648\u062a \u0627\u062e\u062a\u0631\u0627\u0642 \u0642\u0648\u064a', 'callback_data': 'hack_power'}],
                    [{'text': '\U0001f4ac \u0644\u0644\u062a\u0648\u0627\u0635\u0644 \u0645\u0639 \u0645\u0637\u0648\u0631 \u0627\u0644\u0628\u0648\u062a', 'url': 'tg://resolve?domain=apk8x'}]
                ]}
                tg('sendMessage', {'chat_id': cid, 'text': txt, 'reply_markup': kb})
    start_response('200 OK', [('Content-Type', 'text/plain')])
    return [b'OK']
