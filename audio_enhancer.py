import os
import torch
import soundfile as sf
import numpy as np
from resemble_enhance.enhancer.inference import denoise, enhance

class AudioEnhancer:
    def __init__(self, device=None):
        """初始化音频增强器"""
        if device is None:
            self.device = 'cuda' if torch.cuda.is_available() else 'cpu'
        else:
            self.device = device
        print(f"使用设备: {self.device}")
    
    def enhance(self, input_path, output_path, denoise_only=False, lambd=0.8, tau=0.6, solver='midpoint'):
        """
        增强音频
        
        Args:
            input_path: 输入音频路径
            output_path: 输出音频路径
            denoise_only: 是否只去噪
            lambd: 去噪强度 (0-1)
            tau: 先验温度
            solver: 求解器 ('midpoint' 或 'euler')
        """
        try:
            # 加载音频
            audio, sr = sf.read(input_path)
            
            # 确保是单声道
            if len(audio.shape) > 1:
                audio = audio.mean(axis=1)
            
            # 转换为 torch tensor
            audio_tensor = torch.tensor(audio, dtype=torch.float32).to(self.device)
            
            if denoise_only:
                # 只去噪
                enhanced, _ = denoise(audio_tensor, sr, self.device, lambd=lambd)
            else:
                # 完整增强（去噪 + 增强）
                enhanced, _ = enhance(audio_tensor, sr, self.device, lambd=lambd, tau=tau, solver=solver)
            
            # 转换回 numpy 并保存
            enhanced_np = enhanced.cpu().numpy()
            sf.write(output_path, enhanced_np, sr)
            print(f"音频增强完成: {output_path}")
            return True
            
        except Exception as e:
            print(f"音频增强失败: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    def denoise_only(self, input_path, output_path, lambd=0.8):
        """仅去噪"""
        return self.enhance(input_path, output_path, denoise_only=True, lambd=lambd)
