class PlayfairCipher:
    def generate_matrix(self, key):
        key = key.upper().replace('J', 'I')
        seen = []
        for c in key:
            if c.isalpha() and c not in seen:
                seen.append(c)
        for c in 'ABCDEFGHIKLMNOPQRSTUVWXYZ':
            if c not in seen:
                seen.append(c)
        matrix = [seen[i*5:(i+1)*5] for i in range(5)]
        return matrix

    def find_pos(self, matrix, char):
        for r in range(5):
            for c in range(5):
                if matrix[r][c] == char:
                    return r, c
        return None

    def prepare_text(self, text):
        text = text.upper().replace('J', 'I')
        text = ''.join([c for c in text if c.isalpha()])
        result = []
        i = 0
        while i < len(text):
            a = text[i]
            if i + 1 < len(text):
                b = text[i+1]
                if a == b:
                    result.append(a)
                    result.append('X')
                    i += 1
                else:
                    result.append(a)
                    result.append(b)
                    i += 2
            else:
                result.append(a)
                result.append('X')
                i += 1
        return result

    def encrypt(self, text, key):
        matrix = self.generate_matrix(key)
        steps = []
        steps.append({
            'type': 'formula',
            'title': 'Aturan Enkripsi Playfair',
            'rules': [
                'Jika dua huruf dalam baris yang sama: geser ke KANAN (+1 kolom, wrapping)',
                'Jika dua huruf dalam kolom yang sama: geser ke BAWAH (+1 baris, wrapping)',
                'Jika membentuk persegi panjang: tukar kolom masing-masing huruf'
            ]
        })
        steps.append({
            'type': 'playfair_matrix',
            'title': f'Matriks Playfair 5×5 (Key: {key.upper()})',
            'matrix': matrix,
            'key': key.upper()
        })
        prepared = self.prepare_text(text)
        steps.append({
            'type': 'text_prep',
            'title': 'Persiapan Teks (Digram)',
            'original': text,
            'prepared': ''.join(prepared),
            'pairs': [prepared[i]+prepared[i+1] for i in range(0, len(prepared), 2)],
            'note': 'J→I, huruf dobel dipisah dengan X, panjang ganjil ditambah X'
        })
        pairs = []
        result_chars = []
        for i in range(0, len(prepared), 2):
            a, b = prepared[i], prepared[i+1]
            ra, ca = self.find_pos(matrix, a)
            rb, cb = self.find_pos(matrix, b)
            if ra == rb:
                ea = matrix[ra][(ca+1) % 5]
                eb = matrix[rb][(cb+1) % 5]
                rule = 'baris sama → geser kanan'
            elif ca == cb:
                ea = matrix[(ra+1) % 5][ca]
                eb = matrix[(rb+1) % 5][cb]
                rule = 'kolom sama → geser bawah'
            else:
                ea = matrix[ra][cb]
                eb = matrix[rb][ca]
                rule = 'persegi → tukar kolom'
            pairs.append({
                'pair': a+b,
                'pos_a': (ra, ca),
                'pos_b': (rb, cb),
                'rule': rule,
                'result': ea+eb
            })
            result_chars.extend([ea, eb])
        steps.append({
            'type': 'playfair_pairs',
            'title': 'Proses Enkripsi Digram',
            'pairs': pairs,
            'matrix': matrix
        })
        result = ''.join(result_chars)
        steps.append({
            'type': 'result',
            'title': 'Hasil Enkripsi',
            'plaintext': ''.join(prepared),
            'ciphertext': result
        })
        return result, steps

    def decrypt(self, text, key):
        matrix = self.generate_matrix(key)
        steps = []
        steps.append({
            'type': 'formula',
            'title': 'Aturan Dekripsi Playfair',
            'rules': [
                'Jika dua huruf dalam baris yang sama: geser ke KIRI (-1 kolom, wrapping)',
                'Jika dua huruf dalam kolom yang sama: geser ke ATAS (-1 baris, wrapping)',
                'Jika membentuk persegi panjang: tukar kolom masing-masing huruf'
            ]
        })
        steps.append({
            'type': 'playfair_matrix',
            'title': f'Matriks Playfair 5×5 (Key: {key.upper()})',
            'matrix': matrix,
            'key': key.upper()
        })
        text_clean = text.upper().replace('J','I')
        text_clean = ''.join([c for c in text_clean if c.isalpha()])
        prepared = list(text_clean)
        pairs = []
        result_chars = []
        for i in range(0, len(prepared), 2):
            if i+1 >= len(prepared):
                break
            a, b = prepared[i], prepared[i+1]
            ra, ca = self.find_pos(matrix, a)
            rb, cb = self.find_pos(matrix, b)
            if ra == rb:
                ea = matrix[ra][(ca-1) % 5]
                eb = matrix[rb][(cb-1) % 5]
                rule = 'baris sama → geser kiri'
            elif ca == cb:
                ea = matrix[(ra-1) % 5][ca]
                eb = matrix[(rb-1) % 5][cb]
                rule = 'kolom sama → geser atas'
            else:
                ea = matrix[ra][cb]
                eb = matrix[rb][ca]
                rule = 'persegi → tukar kolom'
            pairs.append({
                'pair': a+b,
                'pos_a': (ra, ca),
                'pos_b': (rb, cb),
                'rule': rule,
                'result': ea+eb
            })
            result_chars.extend([ea, eb])
        steps.append({
            'type': 'playfair_pairs',
            'title': 'Proses Dekripsi Digram',
            'pairs': pairs,
            'matrix': matrix
        })
        result = ''.join(result_chars)
        steps.append({
            'type': 'result',
            'title': 'Hasil Dekripsi',
            'plaintext': result,
            'ciphertext': text_clean
        })
        return result, steps
