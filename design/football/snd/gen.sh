# gen.sh name seconds "prompt"
python3 -c 'import json,sys;print(json.dumps({"text":sys.argv[2],"duration_seconds":float(sys.argv[1]),"prompt_influence":0.45,"model_id":"eleven_text_to_sound_v2"}))' "$2" "$3" | curl -sS -m 50 -X POST -H 'Content-Type: application/json' -d @- -D "$1.h" -o "$1.mp3" -w "$1 %{http_code} %{size_download}\n" https://api.elevenlabs.io/v1/sound-generation
