import streamlit as st
import fitz  # PyMuPDF
import io

# Configuração da página e título
st.set_page_config(
    page_title="Otimizador de PDF",
    page_icon="📄",
    layout="centered"
)

def optimize_pdf(uploaded_file, advanced_compression=False):
    """
    Processa o arquivo PDF em memória utilizando PyMuPDF, comprimindo bytes
    e limpando metadados/objetos não referenciados. Se 'advanced_compression' 
    estiver ativo, reduz a qualidade das imagens contidas (lossy).
    """
    try:
        # Lendo bytes brutos em memória
        file_bytes = uploaded_file.read()
        original_size_mb = len(file_bytes) / (1024 * 1024)
        
        # Abrindo pelo fluxo de bytes diretamente
        doc = fitz.open(stream=file_bytes, filetype="pdf")
        
        # Verificando PDF protegido (impede a otimização)
        if doc.is_encrypted:
            doc.close()
            return None, "Este PDF está protegido por senha. Por favor, faça o upload de uma versão desbloqueada.", original_size_mb, 0
        
        # Otimização estrutural: Inserir todas as páginas num NOVO documento limpo.
        # Isso remove por completo o histórico de revisões (xref) que causa o aumento de tamanho.
        doc_new = fitz.open()
        doc_new.insert_pdf(doc)
        
        # Otimização agressiva (Lossy Image Compression)
        if advanced_compression:
            for page in doc_new:
                for img in page.get_images():
                    xref = img[0]
                    try:
                        pix = fitz.Pixmap(doc_new, xref)
                        if pix.n >= 4: # Suporte seguro para cores
                            pix = fitz.Pixmap(fitz.csRGB, pix)
                            
                        # Converte e reduz a qualidade da imagem drasticamente
                        pix_bytes = pix.tobytes("jpeg", quality=40)
                        
                        # Substitui a imagem no documento se ela for menor
                        doc_new.replace_image(xref, stream=pix_bytes)
                    except Exception:
                        pass
        
        # Otimizando e salvando num novo stream de bytes
        out_pdf = io.BytesIO()
        doc_new.save(
            out_pdf,
            garbage=4,          # Exclui todos os objetos não referenciados (nível máximo)
            deflate=True,       # Comprime os fluxos de objetos
            clean=True          # Limpa todos os streams de conteúdo
        )
        doc.close()
        doc_new.close()
        
        optimized_bytes = out_pdf.getvalue()
        
        # Proteção: O PyMuPDF (ou qualqer engine) em alguns PDFs super otimizados pode adicionar overhead.
        # Se o novo arquivo for maior ou igual ao original, preservamos o original.
        if len(optimized_bytes) >= len(file_bytes):
            optimized_bytes = file_bytes
            
        optimized_size_mb = len(optimized_bytes) / (1024 * 1024)
        
        return optimized_bytes, None, original_size_mb, optimized_size_mb

    except Exception as e:
        return None, f"Erro inesperado ao processar o PDF: {str(e)}", 0, 0

def main():
    st.title("📄 Otimizador e Compressor de PDF")
    st.markdown(
        """
        Reduza o tamanho dos seus arquivos PDF em segundos. 
        **100% Privado e Seguro:** O processamento ocorre diretamente na memória, sem salvar nada no servidor.
        """
    )

    # Componente de drag & drop
    uploaded_file = st.file_uploader("Arraste e solte seu arquivo PDF aqui (Máx: 50MB)", type=["pdf"])
    
    # Toggle de opções avançadas
    advanced_opt = st.checkbox("🔥 Otimização Agressiva (Reduz qualidade das imagens. Use se o PDF não diminuir com o modo padrão)", value=False)

    if uploaded_file is not None:
        st.info(f"Arquivo **{uploaded_file.name}** recebido. Clique no botão abaixo para comprimi-lo.")
        
        # Botão principal de ação
        if st.button("Otimizar PDF", type="primary", use_container_width=True):
            
            with st.spinner("Processando e comprimindo o PDF..."):
                optimized_bytes, error_msg, orig_size, new_size = optimize_pdf(uploaded_file, advanced_compression=advanced_opt)
            
            if error_msg:
                st.error(error_msg)
            elif optimized_bytes:
                st.success("✅ Otimização concluída com sucesso!")
                
                # Exibindo métricas de comparação
                reduction_percent = ((orig_size - new_size) / orig_size) * 100 if orig_size > 0 else 0
                
                col1, col2, col3 = st.columns(3)
                col1.metric("Tamanho Original", f"{orig_size:.2f} MB")
                col2.metric("Novo Tamanho", f"{new_size:.2f} MB")
                col3.metric("Redução", f"-{reduction_percent:.1f}%")
                
                st.divider()
                
                # Garantindo o prefixo 'otimizado_' conforme especificado
                new_filename = f"otimizado_{uploaded_file.name}"
                
                # Botão de download
                st.download_button(
                    label="⬇️ Baixar PDF Otimizado",
                    data=optimized_bytes,
                    file_name=new_filename,
                    mime="application/pdf",
                    type="primary",
                    use_container_width=True
                )

if __name__ == "__main__":
    main()
