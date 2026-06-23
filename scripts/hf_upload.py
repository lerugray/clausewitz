from huggingface_hub import HfApi

api = HfApi()
repo = "lerugray/clausewitz-7b"
print("create_repo", repo, flush=True)
api.create_repo(repo, repo_type="model", exist_ok=True, private=False)


def up(local, remote):
    print("uploading", remote, "from", local, flush=True)
    api.upload_file(path_or_fileobj=local, path_in_repo=remote, repo_id=repo)
    print("  done", remote, flush=True)


# Windows-style paths — the raybrain venv python is the Windows interpreter.
up("D:/models/clausewitz/MODEL_CARD.md", "README.md")
up("D:/models/clausewitz/Modelfile.clausewitz-discuss.portable", "Modelfile.clausewitz-discuss")
up("D:/models/clausewitz/Modelfile.clausewitz-advisor.portable", "Modelfile.clausewitz-advisor")
up("D:/models/clausewitz/clausewitz-qwen2-5-7b-instruct-Q5_K_M.gguf",
   "clausewitz-qwen2-5-7b-instruct-Q5_K_M.gguf")
print("UPLOAD_COMPLETE https://huggingface.co/" + repo, flush=True)
