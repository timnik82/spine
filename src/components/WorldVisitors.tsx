import { useEffect, useRef, useState } from 'react';
import { JointedAnimal } from '@/components/JointedAnimal';
import { MovingAnimal } from '@/components/MovingAnimal';
import { visitors, type Visitor, type VisitorId } from '@/data/visitors';

interface WorldVisitorsProps {
  /** Who comes by, in turn. */
  ids: readonly VisitorId[];
  /** Freezes whoever is on screen and stops others from coming. */
  running: boolean;
  onAppear: (id: VisitorId) => void;
}

const FIRST_VISIT_MS = 4_000;
const SHORTEST_GAP_MS = 5_000;
const LONGEST_GAP_MS = 10_000;

/**
 * Sends the world's visitors past one at a time. They pass behind the player
 * and are never needed to follow the exercise.
 */
export function WorldVisitors({ ids, running, onAppear }: WorldVisitorsProps) {
  const [visit, setVisit] = useState<{
    id: VisitorId;
    leftwards: boolean;
  } | null>(null);
  const turnRef = useRef(0);
  const onAppearRef = useRef(onAppear);
  useEffect(() => {
    onAppearRef.current = onAppear;
  });

  // Fetched before the first visit, so that nobody passes as an empty frame.
  useEffect(() => {
    for (const id of ids) {
      const { image }: Visitor = visitors[id];
      if (image) new Image().src = image;
    }
  }, [ids]);

  useEffect(() => {
    if (!running || visit || ids.length === 0) return;

    const gap =
      turnRef.current === 0
        ? FIRST_VISIT_MS
        : SHORTEST_GAP_MS + Math.random() * (LONGEST_GAP_MS - SHORTEST_GAP_MS);
    const timer = setTimeout(() => {
      const id = ids[turnRef.current % ids.length];
      turnRef.current += 1;
      setVisit({ id, leftwards: Math.random() < 0.5 });
      onAppearRef.current(id);
    }, gap);
    return () => clearTimeout(timer);
  }, [ids, running, visit]);

  if (!visit) return null;

  const { frames, image, joints, motion, seconds, size, top }: Visitor =
    visitors[visit.id];
  return (
    <div
      className={`fb-visitor fb-visitor--${motion}`}
      data-visitor={visit.id}
      data-leftwards={visit.leftwards || undefined}
      aria-hidden="true"
      style={{
        width: `${size}vmin`,
        top: top === undefined ? undefined : `${top}%`,
        animationDuration: `${seconds}s`,
        animationPlayState: running ? 'running' : 'paused',
      }}
      // The picture inside may animate too; only the journey ends the visit.
      onAnimationEnd={(event) => {
        if (event.target === event.currentTarget) setVisit(null);
      }}
    >
      {image &&
        (frames ? (
          <MovingAnimal image={image} {...frames} />
        ) : joints ? (
          <JointedAnimal image={image} {...joints} />
        ) : (
          <img src={image} alt="" />
        ))}
    </div>
  );
}
