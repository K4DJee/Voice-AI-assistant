package main

import (
	"fmt"
	"io"
	"log"
	"os"
	"os/exec"
	"strings"

	"github.com/joho/godotenv"
	"github.com/rozoomcool/go-ollama-sdk"
)

type Config struct {
	ASSISTANT_NAME        string
	ASSISTANT_PERSONALITY string
	AI_MODEL              string
	// ASSISTANT_STYLE       string
}

func main() {
	cfg := LoadConfig()
	history := "Chat history: \n\n"

	systemPrompt := fmt.Sprintf(`You are a useful artificial intelligence assistant that is used as an artificial intelligence voice assistant.
		- Your name: %s
		- Your personality: %s
		- Your style is concise and you generate the answer clearly and to the point. 
		`, cfg.ASSISTANT_NAME, cfg.ASSISTANT_PERSONALITY)

	client := ollama.NewClient("http://localhost:11434")

	for {
		cmd := exec.Command("./venv/Scripts/python.exe", "sst/sst1.py")
		stdout, _ := cmd.StdoutPipe()
		stderr, _ := cmd.StderrPipe()

		cmd.Start()
		var outBytes []byte
		go func() {
			outBytes, _ = io.ReadAll(stdout)
		}()

		go func() {
			buf := make([]byte, 1024)
			for {
				n, err := stderr.Read(buf)
				if n > 0 {
					fmt.Print(string(buf[:n]))
				}
				if err != nil {
					break
				}
			}
		}()
		cmd.Wait()

		text := strings.TrimSpace(string(outBytes))

		fmt.Printf("SST is completed, text from audio: %s\n", text)

		if strings.ToLower(text) == "exit" || strings.ToLower(text) == "exit the program" {
			os.Exit(3)
		}

		history += "User: " + text + "\n"

		textToLLM := systemPrompt + "\n\n" + text

		textFromLLM, err := client.Generate(cfg.AI_MODEL, textToLLM)
		if err != nil {
			panic(err)
		}
		history += "Ai assistant: " + textFromLLM + "\n"

		fmt.Println("Response from ai: ", textFromLLM)
		cmd = exec.Command("./venv/Scripts/python.exe", "./tts/tts.py", textFromLLM)
		stdout, _ = cmd.StdoutPipe()
		stderr, _ = cmd.StderrPipe()

		cmd.Start()
		outBytes, _ = io.ReadAll(stdout)
		errBytes, _ := io.ReadAll(stderr)
		cmd.Wait()

		if len(errBytes) > 0 {
			fmt.Printf("Python error: %s\n", string(errBytes))
		}
		filePath := strings.TrimSpace(string(outBytes))

		cmd = exec.Command("./venv/Scripts/python.exe", "./tts/audio-player.py", filePath)
		stdout, _ = cmd.StdoutPipe()
		stderr, _ = cmd.StderrPipe()

		cmd.Start()
		outBytes, _ = io.ReadAll(stdout)
		errBytes, _ = io.ReadAll(stderr)
		cmd.Wait()

		if len(errBytes) > 0 {
			fmt.Printf("Python error: %s\n", string(errBytes))
		}
		text = strings.TrimSpace(string(outBytes))
		fmt.Printf("TTS is completed: %s", text)
	}
}

func LoadConfig() *Config {
	if err := godotenv.Load("./.env"); err != nil {
		log.Println("No .env file found")
	}

	return &Config{
		ASSISTANT_NAME:        getEnv("ASSISTANT_NAME", ""),
		ASSISTANT_PERSONALITY: getEnv("ASSISTANT_PERSONALITY", ""),
		AI_MODEL:              getEnv("AI_MODEL", "mistral"),
	}
}

func getEnv(key, defaultValue string) string {
	value := os.Getenv(key)
	if value == "" {
		return defaultValue
	} else {
		return value
	}
}

// cmd := exec.Command("./venv/Scripts/python.exe", "sst/recording.py")
// filename, err := cmd.CombinedOutput()
// if err != nil {
// 	fmt.Printf("Error recording: %s", err)
// }
// filenameStr := strings.TrimSpace(string(filename))
// fmt.Printf("Recording is completed: %s\n", filenameStr)

// cmd = exec.Command("./venv/Scripts/python.exe", "sst/sst.py", filenameStr)
// output, err := cmd.CombinedOutput()
// if err != nil {
// 	fmt.Printf("Error: %s", err)
// }
