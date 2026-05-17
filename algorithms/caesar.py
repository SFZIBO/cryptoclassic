class CaesarCipher:
    def encrypt(self, text, key):
        result = []
        steps = []
        steps.append({
            'type': 'formula',
            'title': 'Rumus Enkripsi Caesar',
            'content': 'E(x) = (x + k) mod 26',
            'description': f'Dimana x = nilai numerik huruf (A=0, B=1, ..., Z=25), k = {key} (shift key)'
        })
        char_steps = []
        for char in text:
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                x = ord(char) - base
                shifted = (x + key) % 26
                enc_char = chr(shifted + base)
                char_steps.append({
                    'original': char,
                    'numeric': x,
                    'formula': f'({x} + {key}) mod 26 = {shifted}',
                    'result': enc_char
                })
                result.append(enc_char)
            else:
                char_steps.append({
                    'original': char,
                    'numeric': '-',
                    'formula': 'tidak diubah (bukan huruf)',
                    'result': char
                })
                result.append(char)
        steps.append({
            'type': 'table',
            'title': 'Proses Enkripsi Karakter per Karakter',
            'char_steps': char_steps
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
        steps.append({
            'type': 'formula',
            'title': 'Rumus Dekripsi Caesar',
            'content': 'D(x) = (x - k + 26) mod 26',
            'description': f'Dimana x = nilai numerik huruf (A=0, B=1, ..., Z=25), k = {key} (shift key)'
        })
        char_steps = []
        for char in text:
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                x = ord(char) - base
                shifted = (x - key + 26) % 26
                dec_char = chr(shifted + base)
                char_steps.append({
                    'original': char,
                    'numeric': x,
                    'formula': f'({x} - {key} + 26) mod 26 = {shifted}',
                    'result': dec_char
                })
                result.append(dec_char)
            else:
                char_steps.append({
                    'original': char,
                    'numeric': '-',
                    'formula': 'tidak diubah (bukan huruf)',
                    'result': char
                })
                result.append(char)
        steps.append({
            'type': 'table',
            'title': 'Proses Dekripsi Karakter per Karakter',
            'char_steps': char_steps
        })
        steps.append({
            'type': 'result',
            'title': 'Hasil Dekripsi',
            'plaintext': ''.join(result),
            'ciphertext': text
        })
        return ''.join(result), steps
