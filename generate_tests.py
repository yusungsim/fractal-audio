import numpy as np
from scipy.io import wavfile

def generate_test_wavs():
    sr = 44100
    duration = 15 # 15초 길이
    t = np.linspace(0, duration, int(sr * duration), endpoint=False)
    
    print("테스트용 .wav 오디오 파일 4종 생성을 시작합니다...")

    # 1. 고정된 음높이의 사인파 (HFD ~ 1.0)
    # 440Hz 단일 주파수
    wave1 = np.sin(2 * np.pi * 440.0 * t)
    
    # 2. 노이즈로 꽉 찬 음원 (HFD ~ 2.0)
    # -1.0 ~ 1.0 사이의 난수 분포 (백색 소음)
    wave2 = np.random.uniform(-1.0, 1.0, len(t))
    
    # 3. 클래식 느낌의 모사 (낮은 HFD)
    # C 메이저 화음을 부드러운 사인파로 구성하고 느린 볼륨 변화(Envelope) 적용
    f_c, f_e, f_g = 261.63, 329.63, 392.00
    chords = (np.sin(2 * np.pi * f_c * t) + np.sin(2 * np.pi * f_e * t) + np.sin(2 * np.pi * f_g * t)) / 3.0
    envelope = np.sin(2 * np.pi * 0.2 * t) * 0.4 + 0.6 # 0.2Hz 주기로 천천히 일렁임
    wave3 = chords * envelope
    
    # 4. IDM / 글리치 모사 (높은 HFD)
    # 빈 공간에 짧고 날카로운 노이즈 파편들과 사각파 스터터링(Stuttering) 삽입
    wave4 = np.zeros_like(t)
    
    # 무작위 위치에 짧은 글리치 노이즈 200개 타격
    for _ in range(200):
        start = np.random.randint(0, len(t) - sr//10)
        length = np.random.randint(sr//100, sr//20) # 10ms ~ 50ms 길이의 파편
        wave4[start:start+length] += np.random.uniform(-1.0, 1.0, length)
        
    # 초당 8번(8Hz) 끊어지며 찢어지는 고주파 사각파 추가
    stutter_envelope = (np.sign(np.sin(2 * np.pi * 8 * t)) + 1) / 2 
    square_wave = np.sign(np.sin(2 * np.pi * 800 * t))
    wave4 += stutter_envelope * square_wave * 0.5

    # --- 16-bit PCM 포맷으로 정규화 및 저장하는 헬퍼 함수 ---
    def save_wav(filename, audio_data):
        # 파형이 클리핑되지 않도록 최대 진폭을 1.0으로 정규화
        audio_data = audio_data / np.max(np.abs(audio_data))
        # -32768 ~ 32767 범위의 16비트 정수로 변환
        audio_int16 = np.int16(audio_data * 32767)
        wavfile.write(filename, sr, audio_int16)
        print(f" -> 완료: {filename} 생성됨.")

    save_wav("test1_sine.wav", wave1)
    save_wav("test2_noise.wav", wave2)
    save_wav("test3_classical.wav", wave3)
    save_wav("test4_glitch.wav", wave4)
    
    print("모든 테스트 파일이 성공적으로 생성되었습니다!")

if __name__ == "__main__":
    generate_test_wavs()