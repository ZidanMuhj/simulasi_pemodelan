import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LinearRegression


df = pd.read_csv('dataset_kelulusan_mahasiswa.csv')


df['Pekerjaan_Num'] = df['Pekerjaan Sambil Kuliah'].map({'Ya': 1, 'Tidak': 0})
df['Kehadiran_Num'] = df['Kategori Kehadiran'].map({'Rendah': 0, 'Sedang': 1, 'Tinggi': 2})


features = ['IPK', 'Mata Kuliah Tidak Lulus', 'Jumlah Cuti Akademik', 'Pekerjaan_Num', 'Kehadiran_Num']
X = df[features]


y_class = df['Status Kelulusan']
model_clf = DecisionTreeClassifier(max_depth=3, random_state=42)
model_clf.fit(X, y_class)
df['Klasifikasi_Kelayakan'] = model_clf.predict(X)
df['Klasifikasi_Kelayakan'] = df['Klasifikasi_Kelayakan'].map({1: 'Layak', 0: 'Tidak Layak'})


y_reg = df['Jumlah Semester']
model_reg = LinearRegression()
model_reg.fit(X, y_reg)
df['Prediksi_Lama_Semester'] = model_reg.predict(X).round(1)


output_cols = [
    'IPK', 'Mata Kuliah Tidak Lulus', 'Kategori Kehadiran', 
    'Status Kelulusan', 'Klasifikasi_Kelayakan', 
    'Jumlah Semester', 'Prediksi_Lama_Semester'
]
df[output_cols].to_csv('Hasil_Simulasi_Kelulusan.csv', index=False)

print("Proses Selesai! File 'Hasil_Simulasi_Kelulusan.csv' telah siap.")