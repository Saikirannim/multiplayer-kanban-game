// src/components/pixi/graphics/Circle.jsx
import React, { useEffect, useRef } from 'react';
import * as PIXI from 'pixi.js';

const Circle = ({ app, x = 300, y = 300, radius = 50, color = 0xde3249 }) => {
  const circleRef = useRef(null);

  useEffect(() => {
    // Create graphics object
    const graphics = new PIXI.Graphics();

    // Draw circle
    graphics.beginFill(color);
    graphics.drawCircle(x, y, radius);
    graphics.endFill();

    // Make interactive
    graphics.interactive = true;
    graphics.buttonMode = true;

    // Add to Pixi stage
    app.stage.addChild(graphics);
    circleRef.current = graphics;

    // Handle click to change color
    const onClick = () => {
      graphics.tint = Math.random() * 0xFFFFFF;
    };
    graphics.on('pointerdown', onClick);

    // Cleanup on unmount
    return () => {
      graphics.off('pointerdown', onClick);
      app.stage.removeChild(graphics);
      graphics.destroy();
    };
  }, [app, x, y, radius, color]);

  return null;
};

export default Circle;
