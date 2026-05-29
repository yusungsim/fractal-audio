import argparse
import librosa
import antropy as ant
import numpy as np
import sys

def calculate_fractal_dimension(file_path):
    print(f"[{file_path}] 파일을 분석 중입니다...")
    
    try:
        # sr=None을 설정하여 FLAC 원본 샘플링 레이트를 훼손 없이 그대로 유지합니다.
        # mono=True로 설정하여 스테레오 채널을 단일 채널로 병합하여 연산량을 줄입니다.
        y, sr = librosa.load(file_path, sr=None, mono=True)
    except Exception as e:
        print(f"오디오 파일을 불러오는 중 오류가 발생했습니다: {e}")
        sys.exit(1)
        
    print(f"원본 샘플링 레이트: {sr} Hz")
    print(f"총 샘플 수: {len(y)} 개")
    
    # 주의: 고해상도 무손실 음원(FLAC)의 전체 곡 분석은 CPU와 메모리 자원을 많이 소모합니다.
    # 연산이 너무 오래 걸릴 경우, 아래 코드의 주석을 해제하여 30초 구간만 분석할 수 있습니다.
    # y = y[sr*30 : sr*60] 
    
    print("히구치 프랙탈 차원(HFD)을 연산하고 있습니다. 잠시만 기다려 주십시오...")
    
    # 히구치 프랙탈 차원 계산
    fractal_dim = ant.higuchi_fd(y)
    
    print("-" * 45)
    print(f"분석 완료: {file_path}")
    print(f"오디오 파형의 프랙탈 차원 (HFD): {fractal_dim:.4f}")
    print("-" * 45)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="FLAC 오디오 파일의 프랙탈 차원(HFD)을 계산하는 스크립트입니다.")
    parser.add_argument("file_path", type=str, help="분석할 오디오 파일의 절대 경로 또는 상대 경로")
    
    args = parser.parse_args()
    calculate_fractal_dimension(args.file_path)
