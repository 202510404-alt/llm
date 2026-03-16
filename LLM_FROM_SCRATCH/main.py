# main.py: 전체 프로세스 실행 진입점

from src.data_loader import MyDataset, get_data_loader
from src.transformer_model import MyTinyLLM
from src.train_and_infer import train_model

if __name__ == "__main__":
    # --- 설정 (실제 구현 시 여기에 파라미터 정의) ---
    VOCAB_SIZE = 10000  # 임시 값
    SEQ_LEN = 128      # 임시 값
    BATCH_SIZE = 4     # 임시 값
    NUM_EPOCHS = 10    # 임시 값

    print("--- 1. 데이터 로딩 준비 ---")
    # NOTE: raw_english_text.txt가 비어있거나 없으면 에러가 날 수 있습니다.
    # 토크나이저와 데이터 로더를 테스트하기 위해 실제 텍스트 파일이 필요합니다.
    
    # 예시: 토크나이저와 데이터 로더 초기화 (실제로는 tokenizer.py에서 로딩해야 함)
    # data_loader = get_data_loader(batch_size=BATCH_SIZE) 
    
    print("--- 2. 모델 초기화 ---")
    # model = MyTinyLLM(vocab_size=VOCAB_SIZE, seq_len=SEQ_LEN)
    # print(model)
    
    print("--- 3. 학습 시작 ---")
    # train_model(model, data_loader, num_epochs=NUM_EPOCHS)
    
    print("프로젝트 구조 생성 완료. 이제 src/ 폴더 안의 파일들을 채워나가세요!")