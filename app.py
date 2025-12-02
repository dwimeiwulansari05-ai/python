import streamlit as st
import numpy as np
import plotly.graph_objects as go

st.set_page_config(page_title="Virtual Lab: Volume Kubus", layout="wide")

# ----------------------- Helper functions -----------------------

def make_cube_mesh(side):
    s = float(side)
    verts = np.array([
        [0, 0, 0],
        [s, 0, 0],
        [s, s, 0],
        [0, s, 0],
        [0, 0, s],
        [s, 0, s],
        [s, s, s],
        [0, s, s],
    ])

    I = [0, 0, 0, 4, 4, 1, 1, 2, 2, 3, 3, 7]
    J = [1, 3, 4, 5, 7, 2, 5, 3, 6, 6, 7, 6]
    K = [3, 1, 5, 7, 5, 0, 6, 0, 1, 2, 4, 4]

    x, y, z = verts[:,0], verts[:,1], verts[:,2]
    return x, y, z, I, J, K


def cube_figure(side, angle_deg=30):
    x, y, z, I, J, K = make_cube_mesh(side)
    mesh = go.Mesh3d(
        x=x, y=y, z=z,
        i=I, j=J, k=K,
        opacity=0.5,
        flatshading=True,
        name='Kubus'
    )

    edges = []
    verts = np.column_stack((x,y,z))
    edge_idx = [
        (0,1),(1,2),(2,3),(3,0),
        (4,5),(5,6),(6,7),(7,4),
        (0,4),(1,5),(2,6),(3,7)
    ]

    for a,b in edge_idx:
        edges.append(go.Scatter3d(
            x=[verts[a,0], verts[b,0]],
            y=[verts[a,1], verts[b,1]],
            z=[verts[a,2], verts[b,2]],
            mode='lines',
            line=dict(width=4)
        ))

    layout = go.Layout(
        scene=dict(
            aspectmode='data',
            xaxis=dict(visible=False),
            yaxis=dict(visible=False),
            zaxis=dict(visible=False)
        ),
        margin=dict(l=0, r=0, b=0, t=0),
        showlegend=False,
    )

    fig = go.Figure(data=[mesh] + edges, layout=layout)

    theta = np.deg2rad(angle_deg)
    r = 2.5 * max(1, float(side))
    camera = dict(eye=dict(x=r*np.cos(theta), y=r*np.sin(theta), z=r*0.6))
    fig.update_layout(scene_camera=camera)
    return fig


# ----------------------- App UI -----------------------

st.title("🔷 Virtual Lab: Volume Kubus")
st.write("Eksperimen dengan panjang rusuk kubus dan lihat bagaimana volume berubah.")

col1, col2 = st.columns([1, 1])

with col1:
    st.header("Pengaturan Kubus")
    s = st.slider("Panjang rusuk (s)", 0.1, 20.0, 3.0, 0.1)
    s_input = st.number_input("Atur nilai s", 0.1, value=float(s), step=0.1, format="%.2f")

    if abs(s_input - s) > 1e-6:
        s = s_input

    st.write("---")
    st.subheader("Rumus dan Perhitungan")
    st.latex(r"V = s^3")

    V = s**3
    st.write(f"1. Hitung s² = {s:.2f} × {s:.2f} = {s*s:.2f}")
    st.write(f"2. Volume = s² × s = {s*s:.2f} × {s:.2f} = {V:.2f}")
    st.success(f"Volume kubus = {V:.2f}")

    st.write("---")
    st.subheader("Mode Perbandingan")
    if st.checkbox("Aktifkan perbandingan beberapa kubus"):
        list_in = st.text_input("Masukkan daftar s (pisahkan koma)", "2, 3.5, 5")
        try:
            vals = [float(x.strip()) for x in list_in.split(",") if x.strip()]
            table = {"s": vals, "Volume (s³)": [round(x**3,3) for x in vals]}
            st.table(table)
        except:
            st.error("Format salah. Gunakan angka dipisah koma.")

with col2:
    st.header("Visualisasi 3D")
    angle = st.slider("Sudut rotasi (°)", 0, 360, 30)
    fig = cube_figure(s, angle_deg=angle)
    st.plotly_chart(fig, use_container_width=True)

    if st.button("Auto-rotate (0°, 90°, 180°, 270°)"):
        cols = st.columns(4)
        for col, a in zip(cols, [0, 90, 180, 270]):
            with col:
                fig = cube_figure(s, angle_deg=a)
                st.plotly_chart(fig, use_container_width=True)

# ----------------------- Quiz -----------------------

st.write("---")
st.header("Latihan Singkat")
q_s = round(np.random.uniform(1.0, 6.0), 1)
st.write(f"Soal: Jika panjang rusuk = {q_s}, berapa volumenya?")

ans = st.text_input("Jawabanmu:")

if st.button("Periksa Jawaban"):
    try:
        user_val = float(ans)
        correct = round(q_s**3, 3)
        if abs(user_val - correct) < 1e-2:
            st.balloons()
            st.success(f"Benar! Volume = {correct}")
        else:
            st.error(f"Belum tepat. Jawaban benar = {correct}")
    except:
        st.error("Masukkan angka valid.")

# ----------------------- Tantangan -----------------------

st.write("---")
st.header("Tantangan")
st.markdown("""
1. Jika s dikali 2, apa yang terjadi pada volume?  
2. Hitung volume untuk s = 7.  
3. Ubah-ubah s hingga volumenya mendekati 1000. Berapa s-nya?  
""")
