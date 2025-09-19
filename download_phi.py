import os
from huggingface_hub import hf_hub_download, login

if __name__ == "__main__":
    # Model to download
    # hf_token = os.getenv("HF_TOKEN")
    # if not hf_token:
    #     raise RuntimeError("⚠️ Setează variabila HF_TOKEN cu tokenul tău Hugging Face!")

    # Login
    login(token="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")
    # model_id = "google/gemma-3-4b-it"

    # # Local folder to save it
    # local_dir = "./gemma-3-4b"

    # print(f"⬇️ Downloading {model_id} to {local_dir} ...")
    gguf_path = hf_hub_download(
        repo_id="unsloth/gemma-3-4B-it-GGUF",           # 👈 AICI e repo_id corect
        filename="gemma-3-4b-it-Q6_K.gguf",              # 👈 AICI e numele fișierului
        local_dir="./",
        local_dir_use_symlinks=False
    )
   
    print(f"✅ Model descărcat la: {gguf_path}")


