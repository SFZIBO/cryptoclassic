import numpy as np
import math

class HillCipher:
    def validate_matrix(self, matrix):
        n = len(matrix)
        if n not in [2, 3]:
            return False, 'Matriks harus berukuran 2x2 atau 3x3'
        for row in matrix:
            if len(row) != n:
                return False, f'Matriks harus persegi {n}x{n}'
        mat = np.array(matrix, dtype=int)
        det = int(round(np.linalg.det(mat))) % 26
        if det == 0:
            return False, 'Determinan matriks = 0, matriks tidak dapat diinvers'
        if math.gcd(det, 26) != 1:
            return False, f'Determinan mod 26 = {det}, tidak relatif prima dengan 26 (gcd={math.gcd(det,26)})'
        return True, ''

    def mod_inverse(self, a, m=26):
        for x in range(1, m):
            if (a * x) % m == 1:
                return x
        return None

    def matrix_mod_inverse(self, matrix, mod=26):
        n = len(matrix)
        mat = np.array(matrix, dtype=float)
        det = int(round(np.linalg.det(mat))) % mod
        det_inv = self.mod_inverse(det % mod, mod)
        adjugate = np.array([[round(c) for c in row] for row in (np.linalg.det(mat) * np.linalg.inv(mat)).tolist()])
        inv = (det_inv * adjugate % mod).astype(int) % mod
        return inv.tolist()

    def encrypt(self, text, matrix):
        n = len(matrix)
        steps = []
        # Clean text
        clean = ''.join([c.upper() for c in text if c.isalpha()])
        while len(clean) % n != 0:
            clean += 'X'
        steps.append({
            'type': 'formula',
            'title': 'Rumus Enkripsi Hill',
            'content': 'C = K · P (mod 26)',
            'description': f'K = matriks kunci {n}x{n}, P = vektor plaintext, C = vektor ciphertext'
        })
        steps.append({
            'type': 'matrix_display',
            'title': 'Matriks Kunci (K)',
            'matrix': matrix,
            'size': n
        })
        steps.append({
            'type': 'text_prep',
            'title': 'Persiapan Teks',
            'original': text,
            'cleaned': clean,
            'note': f'Teks dibersihkan, huruf kecil → kapital, non-huruf dihapus. Padding "X" jika perlu agar kelipatan {n}.'
        })
        blocks = []
        result_chars = []
        for i in range(0, len(clean), n):
            block = clean[i:i+n]
            p_vec = [ord(c) - ord('A') for c in block]
            mat = np.array(matrix)
            p_col = np.array(p_vec)
            c_col = np.dot(mat, p_col) % 26
            c_vec = c_col.tolist()
            c_chars = [chr(int(v) + ord('A')) for v in c_vec]
            calc_detail = []
            for row_idx in range(n):
                terms = [f'{matrix[row_idx][j]}×{p_vec[j]}' for j in range(n)]
                sums = sum(matrix[row_idx][j] * p_vec[j] for j in range(n))
                calc_detail.append(f'[{" + ".join(terms)}] = {sums} mod 26 = {int(c_col[row_idx])}')
            blocks.append({
                'block': block,
                'p_vec': p_vec,
                'matrix': matrix,
                'c_vec': [int(v) for v in c_vec],
                'c_chars': c_chars,
                'calc_detail': calc_detail
            })
            result_chars.extend(c_chars)
        steps.append({
            'type': 'hill_blocks',
            'title': 'Perhitungan Blok per Blok',
            'blocks': blocks,
            'n': n
        })
        result = ''.join(result_chars)
        steps.append({
            'type': 'result',
            'title': 'Hasil Enkripsi',
            'plaintext': clean,
            'ciphertext': result
        })
        return result, steps

    def decrypt(self, text, matrix):
        n = len(matrix)
        steps = []
        clean = ''.join([c.upper() for c in text if c.isalpha()])
        while len(clean) % n != 0:
            clean += 'X'
        inv_matrix = self.matrix_mod_inverse(matrix)
        steps.append({
            'type': 'formula',
            'title': 'Rumus Dekripsi Hill',
            'content': 'P = K⁻¹ · C (mod 26)',
            'description': f'K⁻¹ = invers matriks kunci mod 26, C = vektor ciphertext'
        })
        steps.append({
            'type': 'matrix_display',
            'title': 'Matriks Kunci (K)',
            'matrix': matrix,
            'size': n
        })
        mat_np = np.array(matrix, dtype=float)
        det = int(round(np.linalg.det(mat_np))) % 26
        det_inv = self.mod_inverse(det % 26)
        steps.append({
            'type': 'inverse_matrix',
            'title': 'Perhitungan Matriks Invers (K⁻¹)',
            'original': matrix,
            'inverse': inv_matrix,
            'det': det % 26,
            'det_inv': det_inv,
            'size': n
        })
        blocks = []
        result_chars = []
        for i in range(0, len(clean), n):
            block = clean[i:i+n]
            c_vec = [ord(c) - ord('A') for c in block]
            inv_mat = np.array(inv_matrix)
            c_col = np.array(c_vec)
            p_col = np.dot(inv_mat, c_col) % 26
            p_vec = [int(v) % 26 for v in p_col.tolist()]
            p_chars = [chr(v + ord('A')) for v in p_vec]
            calc_detail = []
            for row_idx in range(n):
                terms = [f'{inv_matrix[row_idx][j]}×{c_vec[j]}' for j in range(n)]
                sums = sum(inv_matrix[row_idx][j] * c_vec[j] for j in range(n))
                calc_detail.append(f'[{" + ".join(terms)}] = {sums} mod 26 = {p_vec[row_idx]}')
            blocks.append({
                'block': block,
                'c_vec': c_vec,
                'matrix': inv_matrix,
                'p_vec': p_vec,
                'p_chars': p_chars,
                'calc_detail': calc_detail
            })
            result_chars.extend(p_chars)
        steps.append({
            'type': 'hill_blocks',
            'title': 'Perhitungan Blok per Blok (menggunakan K⁻¹)',
            'blocks': blocks,
            'n': n,
            'mode': 'decrypt'
        })
        result = ''.join(result_chars)
        steps.append({
            'type': 'result',
            'title': 'Hasil Dekripsi',
            'plaintext': result,
            'ciphertext': clean
        })
        return result, steps
