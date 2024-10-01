// src/components/pixi/sprites/Bunny.jsx
import React, { useEffect, useRef } from 'react';
import * as PIXI from 'pixi.js';

const Bunny = ({ app, x = 100, y = 100 }) => {
  const bunnyRef = useRef(null);

  useEffect(() => {
    // Create bunny sprite
    const texture = PIXI.Texture.from('/assets/images/bunny.png');
    const bunny = new PIXI.Sprite(texture);

    // Set position and anchor
    bunny.x = x;
    bunny.y = y;
    bunny.anchor.set(0.5);

    // Make interactive
    bunny.interactive = true;
    bunny.buttonMode = true;

    // Add to Pixi stage
    app.stage.addChild(bunny);
    bunnyRef.current = bunny;

    // Handle click
    const onClick = () => {
      bunny.x += 10;
      bunny.y += 10;
    };
    bunny.on('pointerdown', onClick);

    // Animate rotation
    const animate = () => {
      bunny.rotation += 0.01;
      app.ticker.add(animate);
    };
    animate();

    // Cleanup on unmount
    return () => {
      bunny.off('pointerdown', onClick);
      app.stage.removeChild(bunny);
      bunny.destroy();
      app.ticker.remove(animate);
    };
  }, [app, x, y]);

  return null; // This component does not render anything in the DOM
};

export default Bunny;
