from flask import Flask, request, render_template, send_file, jsonify
from werkzeug.utils import secure_filename
import os
import sys
from pathlib import Path
import json
import tempfile
import shutil

# 기존 스크립트 import
sys.path.append(os.path.dirname(__file__))
from lecture_photobook import extract_images_from_pdf, extract_text_from_pdf, build_hierarchy_with_claude, generate_photobook_html

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB max
app.config['UPLOAD_FOLDER'] = tempfile.mkdtemp()

ANTHROPIC_API_KEY = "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"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process_pdf():
    try:
        if 'pdf' not in request.files:
            return jsonify({'error': 'PDF 파일이 없습니다'}), 400
        
        pdf_file = request.files['pdf']
        if pdf_file.filename == '':
            return jsonify({'error': 'PDF 파일이 선택되지 않았습니다'}), 400
        
        if not pdf_file.filename.lower().endswith('.pdf'):
            return jsonify({'error': 'PDF 파일만 업로드 가능합니다'}), 400
        
        # 임시 작업 폴더 생성
        work_dir = Path(tempfile.mkdtemp())
        pdf_path = work_dir / secure_filename(pdf_file.filename)
        pdf_file.save(str(pdf_path))
        
        output_dir = work_dir / "output"
        output_dir.mkdir(exist_ok=True)
        
        # 1. 이미지 추출
        images_dir = output_dir / "images"
        images_dir.mkdir(exist_ok=True)
        image_paths, page_image_map = extract_images_from_pdf(str(pdf_path), str(images_dir))
        
        # 2. 텍스트 추출
        pages_data = extract_text_from_pdf(str(pdf_path))
        
        # 3. 계층구조 분석
        hierarchy = build_hierarchy_with_claude(pages_data, ANTHROPIC_API_KEY)
        
        # 4. HTML 생성
        html_path = output_dir / "photobook.html"
        generate_photobook_html(hierarchy, images_dir, page_image_map, str(html_path))
        
        # HTML 파일 읽기
        with open(html_path, 'r', encoding='utf-8') as f:
            html_content = f.read()
        
        # 정리
        shutil.rmtree(work_dir)
        
        return jsonify({
            'success': True,
            'html': html_content,
            'stats': {
                'images': len(image_paths),
                'pages': len(pages_data)
            }
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
