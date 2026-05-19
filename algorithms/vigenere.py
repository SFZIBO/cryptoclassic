class VigenereCipher:
    def encrypt(self, text, key):
        result = []
        steps = []
        key = key.upper()
        steps.append({
            'type': 'formula',
            'title': 'Rumus Enkripsi Vigenère',
            'content': 'Ci = (Pi + Ki) mod 26',
            'description': f'Pi = nilai numerik plaintext, Ki = nilai numerik key "{key}", berulang sesuai panjang teks'
        })
        steps.append({
            'type': 'vigenere_recta',
            'title': 'Tabula Recta (Vigenère Table)',
            'content': 'Tabel pergeseran alfabet untuk setiap kunci A-Z.'
        })
        key_stream = []
        ki = 0
        for char in text:
            if char.isalpha():
                key_stream.append(key[ki % len(key)])
                ki += 1
            else:
                key_stream.append(None)
        char_steps = []
        for i, char in enumerate(text):
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                p = ord(char.upper()) - ord('A')
                k = ord(key_stream[i]) - ord('A')
                c = (p + k) % 26
                enc_char = chr(c + ord('A')) if char.isupper() else chr(c + ord('a'))
                char_steps.append({
                    'original': char,
                    'key_char': key_stream[i],
                    'p_val': p,
                    'k_val': k,
                    'formula': f'({p} + {k}) mod 26 = {c}',
                    'result': enc_char
                })
                result.append(enc_char)
            else:
                char_steps.append({
                    'original': char,
                    'key_char': '-',
                    'p_val': '-',
                    'k_val': '-',
                    'formula': 'tidak diubah',
                    'result': char
                })
                result.append(char)
        steps.append({
            'type': 'vigenere_table',
            'title': 'Proses Enkripsi Karakter per Karakter',
            'char_steps': char_steps,
            'key': key
        })
        steps.append({
            'type': 'result',
            'title': 'Hasil Enkripsi',
            'plaintext': text,
            'ciphertext': ''.join(result)
        })
        return ''.join(result), steps

    def decrypt(self, text, key):
        result = []
        steps = []
        key = key.upper()
        steps.append({
            'type': 'formula',
            'title': 'Rumus Dekripsi Vigenère',
            'content': 'Pi = (Ci - Ki + 26) mod 26',
            'description': f'Ci = nilai numerik ciphertext, Ki = nilai numerik key "{key}"'
        })
        steps.append({
            'type': 'vigenere_recta',
            'title': 'Tabula Recta (Vigenère Table)',
            'content': 'Tabel pergeseran alfabet untuk setiap kunci A-Z.'
        })
        key_stream = []
        ki = 0
        for char in text:
            if char.isalpha():
                key_stream.append(key[ki % len(key)])
                ki += 1
            else:
                key_stream.append(None)
        char_steps = []
        for i, char in enumerate(text):
            if char.isalpha():
                c = ord(char.upper()) - ord('A')
                k = ord(key_stream[i]) - ord('A')
                p = (c - k + 26) % 26
                dec_char = chr(p + ord('A')) if char.isupper() else chr(p + ord('a'))
                char_steps.append({
                    'original': char,
                    'key_char': key_stream[i],
                    'p_val': c,
                    'k_val': k,
                    'formula': f'({c} - {k} + 26) mod 26 = {p}',
                    'result': dec_char
                })
                result.append(dec_char)
            else:
                char_steps.append({
                    'original': char,
                    'key_char': '-',
                    'p_val': '-',
                    'k_val': '-',
                    'formula': 'tidak diubah',
                    'result': char
                })
                result.append(char)
        steps.append({
            'type': 'vigenere_table',
            'title': 'Proses Dekripsi Karakter per Karakter',
            'char_steps': char_steps,
            'key': key
        })
        steps.append({
            'type': 'result',
            'title': 'Hasil Dekripsi',
            'plaintext': ''.join(result),
            'ciphertext': text
        })
        return ''.join(result), steps
