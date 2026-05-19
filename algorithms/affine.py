import math

class AffineCipher:
    VALID_A = [1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25]

    def validate_key(self, a):
        if a not in self.VALID_A:
            return False, f'Nilai a={a} tidak valid. a harus relatif prima dengan 26. Nilai valid: {self.VALID_A}'
        return True, ''

    def mod_inverse(self, a, m=26):
        for x in range(1, m):
            if (a * x) % m == 1:
                return x
        return None

    def encrypt(self, text, a, b):
        result = []
        steps = []
        steps.append({
            'type': 'formula',
            'title': 'Rumus Enkripsi Affine',
            'content': 'E(x) = (a·x + b) mod 26',
            'description': f'Dimana a={a}, b={b}, x = nilai numerik huruf (A=0...Z=25)'
        })
        steps.append({
            'type': 'info',
            'title': 'Syarat Kunci Affine',
            'content': f'a={a} harus relatif prima dengan 26, yaitu gcd(a, 26) = {math.gcd(a, 26)}',
            'valid': math.gcd(a, 26) == 1
        })
        char_steps = []
        for char in text:
            if char.isalpha():
                x = ord(char.upper()) - ord('A')
                c = (a * x + b) % 26
                enc_char = chr(c + ord('A')) if char.isupper() else chr(c + ord('a'))
                char_steps.append({
                    'original': char,
                    'numeric': x,
                    'formula': f'({a}×{x} + {b}) mod 26 = ({a*x + b}) mod 26 = {c}',
                    'result': enc_char
                })
                result.append(enc_char)
            else:
                char_steps.append({
                    'original': char,
                    'numeric': '-',
                    'formula': 'tidak diubah',
                    'result': char
                })
                result.append(char)
        steps.append({
            'type': 'affine_table',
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

    def decrypt(self, text, a, b):
        result = []
        steps = []
        a_inv = self.mod_inverse(a)
        steps.append({
            'type': 'formula',
            'title': 'Rumus Dekripsi Affine',
            'content': 'D(x) = a⁻¹·(x - b) mod 26',
            'description': f'Dimana a={a}, b={b}, a⁻¹={a_inv} (invers modular dari {a} mod 26)'
        })
        steps.append({
            'type': 'inverse_calc',
            'title': 'Perhitungan Invers Modular',
            'content': f'Mencari a⁻¹ dimana (a × a⁻¹) mod 26 = 1',
            'detail': f'({a} × {a_inv}) mod 26 = {(a * a_inv) % 26} ✓'
        })
        char_steps = []
        for char in text:
            if char.isalpha():
                x = ord(char.upper()) - ord('A')
                p = (a_inv * (x - b + 26)) % 26
                dec_char = chr(p + ord('A')) if char.isupper() else chr(p + ord('a'))
                char_steps.append({
                    'original': char,
                    'numeric': x,
                    'formula': f'{a_inv}×({x} - {b} + 26) mod 26 = {a_inv}×{(x - b + 26) % 26} mod 26 = {p}',
                    'result': dec_char
                })
                result.append(dec_char)
            else:
                char_steps.append({
                    'original': char,
                    'numeric': '-',
                    'formula': 'tidak diubah',
                    'result': char
                })
                result.append(char)
        steps.append({
            'type': 'affine_table',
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
