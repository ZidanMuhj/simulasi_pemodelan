import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
from sklearn.preprocessing import MinMaxScaler, LabelEncoder

df = pd.read_csv('dataset_kelulusan_mahasiswa.csv')

df_cleaned = df.dropna().drop_duplicates()

le = LabelEncoder()
df_cleaned['Pekerjaan Sambil Kuliah'] = le.fit_transform(df_cleaned['Pekerjaan Sambil Kuliah'])
kehadiran_map = {'Rendah': 0, 'Sedang': 1, 'Tinggi': 2}
df_cleaned['Kategori Kehadiran'] = df_cleaned['Kategori Kehadiran'].map(kehadiran_map)

numerical_cols = ['IPK', 'Mata Kuliah Tidak Lulus', 'Jumlah Cuti Akademik', 'Jumlah Semester', 'IPS Rata-rata', 'IPS Semester Akhir', 'IPS Tren']
scaler = MinMaxScaler()
df_cleaned[numerical_cols] = scaler.fit_transform(df_cleaned[numerical_cols])

X = df_cleaned.drop('Status Kelulusan', axis=1)
y = df_cleaned['Status Kelulusan']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

clf = DecisionTreeClassifier(max_depth=5, random_state=42)
clf.fit(X_train, y_train)

y_pred = clf.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)
cm = confusion_matrix(y_test, y_pred)

df_metrics = pd.DataFrame({
    'Metrik': ['Accuracy', 'Precision', 'Recall', 'F1-Score'],
    'Nilai': [accuracy, precision, recall, f1]
})
df_metrics.to_csv('evaluasi_metrik_final.csv', index=False)

cm_df = pd.DataFrame(cm, 
                     columns=['Prediksi Tidak Lulus', 'Prediksi Lulus'], 
                     index=['Aktual Tidak Lulus', 'Aktual Lulus'])
cm_df.to_csv('confusion_matrix_final.csv')

df_predictions = X_test.copy()
df_predictions['Status_Asli'] = y_test
df_predictions['Prediksi_Model'] = y_pred
df_predictions.to_csv('hasil_prediksi_detail.csv', index=False)

print("Proses Berhasil! File CSV telah dibuat.")
print("\nRingkasan Metrik:")
print(df_metrics)