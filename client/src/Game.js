import React, { useEffect, useRef, useState } from 'react';
import { useParams } from 'react-router-dom';
import { useSocket } from './SocketContext';
import ChatPanel from './ChatPanel';
import './Game.css';
import * as PIXI from 'pixi.js';
import carpet from './assets/blue.png';
import background from './assets/BACK copy.png';
import room1 from './assets/planningroom.png';
import room2 from './assets/developmentroom.png';
import room3 from './assets/testingroom.png';
import room4 from './assets/serverroom.png';
import vertical from './assets/newvertical.png';
import horizontal from './assets/horizontal.png';
import endTurn from './assets/END TURN.png';
import pickUp from './assets/PICK UP.png';
import rollDice from './assets/ROLL DICE.png';
import scoreboard from './assets/scoreboard1.png';
import popup from './assets/popup.png';

const Game = () => {
    const { playerName } = useParams();
    const socket = useSocket();
    const pixiContainerRef = useRef(null);
    const appRef = useRef(null);
    const [assetsLoaded, setAssetsLoaded] = useState(false);

    // First useEffect: Preload assets
    useEffect(() => {
        console.log("Preloading assets...");

        PIXI.Assets.load([carpet, room1, room2, room3, room4, background, vertical, horizontal, endTurn, pickUp, rollDice, scoreboard, popup])
            .then(() => {
                console.log("Assets preloaded successfully");
                setAssetsLoaded(true);
            })
            .catch((error) => {
                console.error("Error preloading assets:", error);
            });
    }, []);

    useEffect(() => {
        socket.on('alert', (data) => {
            console.log('Alert from server: ' + data.message);
            alert(data.message);
        });

        socket.on('dice_rolled', (data) => {
            console.log('Dice rolled by ${data.player_name}: ${data.dice}');
            const maxMove = data.dice;
            console.log('Player can move up to ${maxMove} tiles.');

            const popupTexture = PIXI.Assets.get(popup);
            const popupSprite = new PIXI.Sprite(popupTexture);
            popupSprite.x = 200;
            popupSprite.y = 150;
            popupSprite.width = 600;
            popupSprite.height = 300;
            const popupText = new PIXI.Text(`${data.player_name} rolled: ${data.dice}, ${data.player_name} can move up to ${maxMove} tiles.`, {
                fontSize: 24,
                fill: 0x000000,
                fontFamily: 'Pixeboy',
                align: 'center'
            });
            popupText.anchor.set(0.5);
            popupText.x = popupSprite.width / 2;
            popupText.y = popupSprite.height / 2;
            popupSprite.addChild(popupText);
            popupSprite.interactive = true;
            popupSprite.buttonMode = true;
            popupSprite.on('pointertap', () => {
                popupSprite.destroy();
            });

            appRef.current.stage.addChild(popupSprite);
        });

        return () => {
            socket.off('alert');
            socket.off('dice_rolled');
        };

    }, [socket]);

    // Initialize Pixi.js after assets are loaded
    useEffect(() => {
        if (!assetsLoaded) return;

        console.log("Initializing Pixi.js...");
        const app = new PIXI.Application();
        app.init({
          width: 1000,
          height: 600,
          background: '#1099bb',
        }).then(() => {
          // Only access app.canvas after the initialization is complete
          console.log("Pixi.js application initialized:", app);

        appRef.current = app;
        if (pixiContainerRef.current) {
            pixiContainerRef.current.appendChild(app.canvas);
            console.log("Pixi.js canvas appended to the container");
        } else {
            console.error("pixiContainerRef.current is null");
        }
        
        const carpetTexture = PIXI.Texture.from(carpet);
        const backgroundTexture = PIXI.Assets.get(background);
        const room1Texture = PIXI.Assets.get(room1);
        const room2Texture = PIXI.Assets.get(room2);
        const room3Texture = PIXI.Assets.get(room3);
        const room4Texture = PIXI.Assets.get(room4);
        const verticalTexture = PIXI.Assets.get(vertical);
        const horizontalTexture = PIXI.Assets.get(horizontal);
        const rollDiceTexture = PIXI.Assets.get(rollDice);
        const pickUpTexture = PIXI.Assets.get(pickUp);
        const endTurnTexture = PIXI.Assets.get(endTurn);
        const scoreboardTexture = PIXI.Assets.get(scoreboard);

        if (carpetTexture && backgroundTexture && room1Texture && room2Texture && room3Texture && room4Texture) {
            const backgroundSprite = new PIXI.Sprite(backgroundTexture);
            backgroundSprite.x = 0;
            backgroundSprite.y = 0;
            backgroundSprite.width = 1000;
            backgroundSprite.height = 600;
            app.stage.addChild(backgroundSprite);

            const scoreboardSprite = new PIXI.Sprite(scoreboardTexture);
            scoreboardSprite.x = 110;
            scoreboardSprite.y = 90;
            scoreboardSprite.width = 440;
            scoreboardSprite.height = 180;
            app.stage.addChild(scoreboardSprite);

            const verticalSprite = new PIXI.Sprite(verticalTexture);
            verticalSprite.x = 670;
            verticalSprite.y = 10;
            verticalSprite.width = 320;
            verticalSprite.height = 580;
            app.stage.addChild(verticalSprite);

            const horizontalSprite = new PIXI.Sprite(horizontalTexture);
            horizontalSprite.x = 5;
            horizontalSprite.y = 545;
            horizontalSprite.width = 650;
            horizontalSprite.height = 50;
            app.stage.addChild(horizontalSprite);

            const pickUpSprite = new PIXI.Sprite(pickUpTexture);
            pickUpSprite.x = 80;
            pickUpSprite.y = 550;
            pickUpSprite.width = 140;
            pickUpSprite.height = 40;
            pickUpSprite.interactive = true;
            pickUpSprite.buttonMode = true;
            pickUpSprite.on('pointerover', () => {
                pickUpSprite.tint = 0xeeeeee;
            });
            pickUpSprite.on('pointerout', () => {
                pickUpSprite.tint = 0xffffff;
            });
            app.stage.addChild(pickUpSprite);

            const rollDiceSprite = new PIXI.Sprite(rollDiceTexture);
            rollDiceSprite.x = 260;
            rollDiceSprite.y = 550;
            rollDiceSprite.width = 140;
            rollDiceSprite.height = 40;
            rollDiceSprite.interactive = true;
            rollDiceSprite.buttonMode = true;
            rollDiceSprite.on('pointerover', () => {
                rollDiceSprite.tint = 0xeeeeee;
            });
            rollDiceSprite.on('pointerout', () => {
                rollDiceSprite.tint = 0xffffff;
            });
            rollDiceSprite.on('pointertap', () => {
                console.log("Roll Dice button clicked");
                socket.emit('roll_dice');
            });
            app.stage.addChild(rollDiceSprite);

            const endTurnSprite = new PIXI.Sprite(endTurnTexture);
            endTurnSprite.x = 440;
            endTurnSprite.y = 550;
            endTurnSprite.width = 140;
            endTurnSprite.height = 40;
            endTurnSprite.interactive = true;
            endTurnSprite.buttonMode = true;
            endTurnSprite.on('pointerover', () => {
                endTurnSprite.tint = 0xeeeeee;
            });
            endTurnSprite.on('pointerout', () => {
                endTurnSprite.tint = 0xffffff;
            });
            app.stage.addChild(endTurnSprite);

            const createCarpetSprite = (x, y, index) => {
                
                const sprite = new PIXI.Sprite(carpetTexture);
                
                sprite.x = x;
                sprite.y = y;
                sprite.width = 110;
                sprite.height = 90;
                sprite.interactive = true;
                sprite.buttonMode = true;

                sprite.id = index; // assigning id
                sprite.on('pointerover', () => {
                    sprite.tint = 0x0080FE;
                });
                sprite.on('pointerout', () => {
                    sprite.tint = 0xffffff;
                });
                sprite.on('pointertap', () => {
                  console.log(`Carpet Sprite Clicked: ${sprite.id}`);
                });
                // Add black outline using PIXI.Graphics
                const outline = new PIXI.Graphics();
                outline.rect(0, 0, 110, 90);
                outline.stroke({width: 2, color: 0x000000});
                outline.position.set(sprite.x, sprite.y);
                app.stage.addChild(sprite);
                app.stage.addChild(outline);
                console.log("Carpet Sprite Dimensions:", sprite.width, sprite.height);
                console.log("Outline Position:", outline.x, outline.y, sprite.width, sprite.height);

            };

            // Use a loop to add multiple carpets
            const carpetPositions = [
                { x: 0, y: 0 }, { x: 110, y: 0 }, { x: 220, y: 0 }, { x: 330, y: 0 },
                { x: 440, y: 0 }, { x: 550, y: 0 }, { x: 550, y: 90 }, { x: 550, y: 180 },
                { x: 550, y: 270 }, { x: 550, y: 360 }, { x: 550, y: 450 }, { x: 440, y: 450 },
                { x: 330, y: 450 }, { x: 220, y: 450 }, { x: 110, y: 450 }, { x: 0, y: 450 },
                { x: 0, y: 360 }, { x: 0, y: 270 }, { x: 0, y: 180 }, { x: 0, y: 90 }
            ];

            carpetPositions.forEach((pos, index) => createCarpetSprite(pos.x, pos.y, index));

            const createRoomSprite = (texture, x, y, width, height) => {
                const sprite = new PIXI.Sprite(texture);
                sprite.x = x;
                sprite.y = y;
                sprite.width = width;
                sprite.height = height;
                sprite.interactive = true;
                sprite.buttonMode = true;
                sprite.on('pointerover', () => {
                  sprite.tint = 0xeeeeee;
                });
                sprite.on('pointerout', () => {
                  sprite.tint = 0xffffff;
                });
                // Add black outline using PIXI.Graphics
                const outline = new PIXI.Graphics();
                outline.rect(0, 0, sprite.width, sprite.height);
                outline.stroke({width: 2, color: 0x000000});
                outline.position.set(sprite.x, sprite.y);
                app.stage.addChild(sprite);
                app.stage.addChild(outline);
            };

            createRoomSprite(room1Texture, 110, 270, 220, 90);
            createRoomSprite(room2Texture, 330, 270, 220, 90);
            createRoomSprite(room3Texture, 110, 360, 220, 90);
            createRoomSprite(room4Texture, 330, 360, 220, 90);

        } else {
            console.error("Failed to get textures from preloaded assets");
        }
      }).catch((error) => {
        console.error("Error initializing Pixi.js application:", error);
      });

        return () => {
            app.destroy(true, { children: true });
            console.log("Pixi.js application destroyed");
        };
    }, [assetsLoaded, socket]);

    return (
        <div className="game">
            <div ref={pixiContainerRef} className="pixi-container"></div>
            <ChatPanel playerName={playerName} />
        </div>
    );
};

export default Game;
