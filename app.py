from flask import Flask, render_template, request
import joblib

# 1️⃣ Create your Flask web app
app = Flask(__name__)

model = joblib.load("data/rna_model.pkl")

# 2️⃣ Define what happens when someone opens your website
@app.route('/', methods=['GET', 'POST'])
def home():
    result = None
    gc_content = 0
    if request.method == 'POST':
        sequence = request.form['sequence'].upper().strip()
        length = len(sequence)

        # --- Count G and C letters ---
        g_count = sequence.count('G')
        c_count = sequence.count('C')

        # --- Calculate GC content percentage ---
        if length > 0:
            gc_content = round(((g_count + c_count) / length) * 100, 2)
        else:
            gc_content = 0

        # --- K-mer frequencies (here k = 2) ---
        k = 2
        kmers = {}
        for i in range(len(sequence) - k + 1):
            kmer = sequence[i:i + k]
            kmers[kmer] = kmers.get(kmer, 0) + 1

        # Normalize by sequence length so it's comparable
        for kmer in kmers:
            kmers[kmer] = round(kmers[kmer] / (length - k + 1), 3)

        # --- Make a summary to show in the result ---
        top_kmers = sorted(kmers.items(), key=lambda x: x[1], reverse=True)[:5]
        top_kmers_str = ", ".join([f"{k}:{v}" for k, v in top_kmers])

        # ---------- MACHINE LEARNING PREDICTION ----------

        features = [[
            length,
            gc_content,
            kmers.get("AA", 0),
            kmers.get("AT", 0)
        ]]

        prediction = model.predict(features)[0]

        if prediction == 0:
            prediction_label = "lncRNA"
        else:
            prediction_label = "mRNA"

        result = (
            f"Prediction: {prediction_label}<br><br>"
            f"Sequence Length: {length}<br>"
            f"GC Content: {gc_content}%<br>"
            f"Top 5 dinucleotides: {top_kmers_str}"
        )

    # 👇 this stays at the end of the function, after everything above
    return render_template('index.html', result=result, gc_content=gc_content)




# 3️⃣ Run the web app
if __name__ == '__main__':
    app.run(debug=True)
