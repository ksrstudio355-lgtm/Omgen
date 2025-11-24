import React, { useState } from 'react';
import {
  Box,
  Container,
  Paper,
  TextField,
  Button,
  Select,
  MenuItem,
  FormControl,
  InputLabel,
  Typography,
  LinearProgress,
  Grid
} from '@mui/material';
import { VideoCall, Image, Movie } from '@mui/icons-material';
import { toast } from 'react-toastify';
import api from '../services/api';

const Generate = () => {
  const [generationType, setGenerationType] = useState('text2video');
  const [prompt, setPrompt] = useState('');
  const [negativePrompt, setNegativePrompt] = useState('');
  const [numFrames, setNumFrames] = useState(24);
  const [guidanceScale, setGuidanceScale] = useState(7.5);
  const [steps, setSteps] = useState(50);
  const [isGenerating, setIsGenerating] = useState(false);
  const [progress, setProgress] = useState(0);
  const [uploadedImage, setUploadedImage] = useState(null);

  const handleGenerate = async () => {
    if (!prompt.trim()) {
      toast.error('Please enter a prompt');
      return;
    }

    setIsGenerating(true);
    setProgress(0);

    try {
      const formData = new FormData();
      formData.append('prompt', prompt);
      formData.append('negative_prompt', negativePrompt);
      formData.append('job_type', generationType);
      formData.append('num_frames', numFrames);
      formData.append('guidance_scale', guidanceScale);
      formData.append('num_inference_steps', steps);

      if (uploadedImage && generationType === 'image2video') {
        formData.append('image', uploadedImage);
      }

      const response = await api.post('/api/generate/start', formData);
      const jobId = response.data.job_id;

      // Poll for status
      const interval = setInterval(async () => {
        const statusResponse = await api.get(`/api/generate/status/${jobId}`);
        const status = statusResponse.data;

        setProgress(status.progress || 0);

        if (status.status === 'completed') {
          clearInterval(interval);
          setIsGenerating(false);
          toast.success('Video generated successfully!');
          // Redirect to video library or display video
        } else if (status.status === 'failed') {
          clearInterval(interval);
          setIsGenerating(false);
          toast.error(status.error_message || 'Generation failed');
        }
      }, 3000); // Poll every 3 seconds

    } catch (error) {
      setIsGenerating(false);
      toast.error('Failed to start generation');
      console.error(error);
    }
  };

  const handleImageUpload = (event) => {
    const file = event.target.files[0];
    if (file) {
      setUploadedImage(file);
      toast.success('Image uploaded successfully');
    }
  };

  return (
    <Container maxWidth="lg" sx={{ mt: 4, mb: 4 }}>
      <Typography variant="h4" gutterBottom>
        Generate AI Video
      </Typography>

      <Grid container spacing={3}>
        <Grid item xs={12} md={8}>
          <Paper sx={{ p: 3 }}>
            <FormControl fullWidth sx={{ mb: 3 }}>
              <InputLabel>Generation Type</InputLabel>
              <Select
                value={generationType}
                onChange={(e) => setGenerationType(e.target.value)}
                disabled={isGenerating}
              >
                <MenuItem value="text2video">
                  <VideoCall sx={{ mr: 1 }} /> Text to Video
                </MenuItem>
                <MenuItem value="image2video">
                  <Image sx={{ mr: 1 }} /> Image to Video
                </MenuItem>
                <MenuItem value="video2video">
                  <Movie sx={{ mr: 1 }} /> Video to Video
                </MenuItem>
              </Select>
            </FormControl>

            {generationType === 'image2video' && (
              <Box sx={{ mb: 3 }}>
                <Button
                  variant="outlined"
                  component="label"
                  disabled={isGenerating}
                >
                  Upload Initial Image
                  <input
                    type="file"
                    hidden
                    accept="image/*"
                    onChange={handleImageUpload}
                  />
                </Button>
                {uploadedImage && (
                  <Typography variant="body2" sx={{ mt: 1 }}>
                    {uploadedImage.name}
                  </Typography>
                )}
              </Box>
            )}

            <TextField
              fullWidth
              multiline
              rows={4}
              label="Prompt"
              value={prompt}
              onChange={(e) => setPrompt(e.target.value)}
              disabled={isGenerating}
              sx={{ mb: 3 }}
              placeholder="Describe the video you want to generate..."
            />

            <TextField
              fullWidth
              multiline
              rows={2}
              label="Negative Prompt"
              value={negativePrompt}
              onChange={(e) => setNegativePrompt(e.target.value)}
              disabled={isGenerating}
              sx={{ mb: 3 }}
              placeholder="What to avoid in the video..."
            />

            <Grid container spacing={2} sx={{ mb: 3 }}>
              <Grid item xs={12} sm={4}>
                <TextField
                  fullWidth
                  type="number"
                  label="Number of Frames"
                  value={numFrames}
                  onChange={(e) => setNumFrames(parseInt(e.target.value))}
                  disabled={isGenerating}
                  inputProps={{ min: 8, max: 120, step: 8 }}
                />
              </Grid>
              <Grid item xs={12} sm={4}>
                <TextField
                  fullWidth
                  type="number"
                  label="Guidance Scale"
                  value={guidanceScale}
                  onChange={(e) => setGuidanceScale(parseFloat(e.target.value))}
                  disabled={isGenerating}
                  inputProps={{ min: 1, max: 20, step: 0.5 }}
                />
              </Grid>
              <Grid item xs={12} sm={4}>
                <TextField
                  fullWidth
                  type="number"
                  label="Steps"
                  value={steps}
                  onChange={(e) => setSteps(parseInt(e.target.value))}
                  disabled={isGenerating}
                  inputProps={{ min: 10, max: 100, step: 10 }}
                />
              </Grid>
            </Grid>

            <Button
              fullWidth
              variant="contained"
              size="large"
              onClick={handleGenerate}
              disabled={isGenerating}
            >
              {isGenerating ? 'Generating...' : 'Generate Video'}
            </Button>

            {isGenerating && (
              <Box sx={{ mt: 3 }}>
                <LinearProgress variant="determinate" value={progress} />
                <Typography variant="body2" sx={{ mt: 1, textAlign: 'center' }}>
                  Progress: {progress}%
                </Typography>
              </Box>
            )}
          </Paper>
        </Grid>

        <Grid item xs={12} md={4}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom>
              Tips
            </Typography>
            <Typography variant="body2" paragraph>
              • Be specific and detailed in your prompts
            </Typography>
            <Typography variant="body2" paragraph>
              • Use negative prompts to avoid unwanted elements
            </Typography>
            <Typography variant="body2" paragraph>
              • Higher steps = better quality but slower
            </Typography>
            <Typography variant="body2" paragraph>
              • Guidance scale controls prompt adherence
            </Typography>
          </Paper>
        </Grid>
      </Grid>
    </Container>
  );
};

export default Generate;
