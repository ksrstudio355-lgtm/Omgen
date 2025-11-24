import React, { useState } from 'react';
import axios from 'axios';

const VideoUpload = ({ onUpload }) => {
  const [prompt, setPrompt] = useState('');
  const [file, setFile] = useState(null);
  const [type, setType] = useState('text');
  const [loading, setLoading] = useState(false);

  const handleFileChange = (e) => setFile(e.target.files[0]);
  const handlePromptChange = (e) => setPrompt(e.target.value);
  const handleTypeChange = (e) => setType(e.target.value);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    let formData = new FormData();
    formData.append('prompt', prompt);
    if (file) formData.append('file', file);
    let endpoint = `/api/generate/${type}`;
    try {
      const res = await axios.post(endpoint, formData);
      onUpload(res.data);
    } catch (err) {
      alert('Upload failed!');
    }
    setLoading(false);
  };

  return (
    <form onSubmit={handleSubmit}>
      <label>
        Prompt:
        <input type="text" value={prompt} onChange={handlePromptChange} />
      </label>
      <label>
        Type:
        <select value={type} onChange={handleTypeChange}>
          <option value="text">Text</option>
          <option value="image">Image</option>
          <option value="video">Video</option>
        </select>
      </label>
      {(type === 'image' || type === 'video') && (
        <input type="file" accept={type === 'image' ? 'image/*' : 'video/*'} onChange={handleFileChange} />
      )}
      <button type="submit" disabled={loading}>{loading ? 'Uploading...' : 'Generate Video'}</button>
    </form>
  );
};

export default VideoUpload;
