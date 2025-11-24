import React from 'react';
import ReactPlayer from 'react-player';

const VideoPlayer = ({ url }) => {
  return (
    <div className="video-player-wrapper">
      <ReactPlayer
        url={url}
        controls
        width="100%"
        height="100%"
        playing={false}
        muted={false}
      />
    </div>
  );
};

export default VideoPlayer;
