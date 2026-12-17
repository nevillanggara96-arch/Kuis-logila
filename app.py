import string
import streamlit as st

st.title("Kuis Tebak-Tebakan Logika")

kuis = [
    {
        "soal": "Ada pesawat bawa 503 batu bata, jatuh satu, jadi berapa sisanya?",
        "jawaban": "502",
        "pesan_benar": "Matematika sederhana, mudah kan?",
        "pesan_salah": "Matematika dasar aja gak bisa. Balik SD lagi sono!!"
    },
    {
        "soal": "Gimana cara masukin gajah kedalam kulkas?",
        "jawaban": "ambil gajahnya buka kulkasnya masukin gajahnya tutup kulkasnya",
        "pesan_benar": "Gampang kan",
        "pesan_salah": "Kan gw gak bilang ukuran kulkasnya"
    },
    {
        "soal": "Gimana cara masukin jerapah kedalam kulkas",
        "jawaban": "ambil jerapahnya buka kulkasnya keluarin gajahnya masukin jerapahnya tutup kulkasnya",
        "pesan_benar": "Kegampangan ya?",
        "pesan_salah": "Keluarin dulu gajahnya"
    },
    {
        "soal": "Singa si raja hutan ulang tahun, semua hewan diundang, tapi ada satu yang gak hadir, siapa itu?",
        "jawaban": "jerapah",
        "pesan_benar": "Cukup Bagus",
        "pesan_salah": "Kan dia masih didalam kulkas"
    },
    {
        "soal": "Ada nenek-nenek mau nyeberang sungai, tapi sungai itu sarang buaya, gimana cara si nenek nyebrang?",
        "jawaban": "berenang",
        "pesan_benar": "Sederhana kan?",
        "pesan_salah": "Kan buaya ke ulang tahun singa"
    },
    {
        "soal": "Tapi si nenek tetep meninggal, kenapa?",
        "jawaban": "kejatuhan batu bata dari langit",
        "pesan_benar": "Pengingat yang baik",
        "pesan_salah": "Pikun"
    },
]

if "indeks" not in st.session_state:
    st.session_state.indeks = 0
    st.session_state.skor = 0
    st.session_state.sudah_jawab = False
    st.session_state.hasil_teks = ""
    st.session_state.benar = False

def bersihkan_teks(teks):
    teks = teks.lower().strip()
    return teks.translate(str.maketrans("", "", string.punctuation))

if st.session_state.indeks < len(kuis):
    data = kuis[st.session_state.indeks]
    st.subheader(f"Kuis {st.session_state.indeks + 1}")
    st.write(data["soal"])

    jawaban_user = st.text_input("Jawaban Kamu:", key=f"input_{st.session_state.indeks}")

    if not st.session_state.sudah_jawab:
        if st.button("Kirim Jawaban"):
            if bersihkan_teks(jawaban_user) == bersihkan_teks(data["jawaban"]):
                st.session_state.skor += 1
                st.session_state.benar = True
                st.session_state.hasil_teks = data["pesan_benar"]
            else:
                st.session_state.benar = False
                st.session_state.hasil_teks = f"Jawabannya adalah: **{data['jawaban']}**\n\n{data['pesan_salah']}"
            st.session_state.sudah_jawab = True
            st.rerun()
    else:
        if st.session_state.benar:
            st.success(st.session_state.hasil_teks)
        else:
            st.error(st.session_state.hasil_teks)

        if st.button("Soal Berikutnya"):
            st.session_state.indeks += 1
            st.session_state.sudah_jawab = False
            st.rerun()
else:
    st.subheader("KUIS SELESAI")
    st.info(f"Skor kamu: {st.session_state.skor}/{len(kuis)}")
    if st.button("Main Lagi"):
        st.session_state.indeks = 0
        st.session_state.skor = 0
        st.session_state.sudah_jawab = False
        st.rerun()
        